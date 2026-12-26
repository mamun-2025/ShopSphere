

from decimal import Decimal, ROUND_HALF_UP

from django.core.exceptions import ValidationError, PermissionDenied
from django.db import transaction

from carts.models import Cart, CartItem
from products.models import Product
from shipping.models import ShippingAddress, ShippingMethod
from shipping.services import calculate_shipping_for_subtotal
from taxes.services import get_default_tax_rate

from .models import Order, OrderItem, OrderCancellation
from coupons.models import Coupon, CouponUsage
from coupons.services import normalize_coupon_code, validate_coupon_instance, calculate_coupon_discount
from django.utils import timezone


ZERO = Decimal("0.00")
CENT = Decimal("0.01")


def money(value):
   return Decimal(str(value)).quantize(
      CENT,
      rounding=ROUND_HALF_UP,
   )


@transaction.atomic
def create_order_from_items(
   *,
   user,
   items,
   shipping_address_id,
   shipping_method_id,
   payment_method=Order.PaymentMethod.COD,
   coupon_code=None,
):
   """
   Create an order from a list of product/quantity pairs.

   Example: 
      items=[
         {"product_id": 10, "quantity": 2},
      ]

   This function does not read, modify, or clear the cart.
   """


   # 1. Validate and normalize requested items.
   if not items:
      raise ValidationError(
         "There are no products to order."
      )

   quantities = {}

   for item in items:

      if not isinstance(item, dict):
         raise ValidationError(
            "Invalid product information."
         )

      try:
         raw_product_id = item["product_id"]
         raw_quantity = item["quantity"]

      except KeyError:
         raise ValidationError(
            "Product ID and quantity are required."
         )

      # Boolean values are not accepted.
      if (
         isinstance(raw_product_id, bool)
         or isinstance(raw_quantity, bool)
      ):
         raise ValidationError(
            "Invalid product or quantity."
         )

      # Accept integer values and digit-only strings
      if not (
         isinstance(raw_product_id, int)
         or (
            isinstance(raw_product_id, str)
            and raw_product_id.isdigit()
         )
      ):
         raise ValidationError("Invalid product ID.")

      if not (
         isinstance(raw_quantity, int)
         or (
            isinstance(raw_quantity, str)
            and raw_quantity.isdigit()
         )
      ):
         raise ValidationError("Invalid quantity.")

      product_id = int(raw_product_id)
      quantity = int(raw_quantity)

      if product_id < 1 or quantity < 1:
         raise ValidationError(
            "Product ID and quantity must be greater than zero."
         )

      quantities[product_id] = (
         quantities.get(product_id, 0) + quantity
      )


   # 2. Lock products and read current database values.
   products = {
      product.pk: product
      for product in (
         Product.objects
         .select_for_update()
         .filter(pk__in=quantities.keys())
         .order_by("pk")
      )
   }

   if len(products) != len(quantities):
      raise ValidationError(
         "One or more products are no longer available."
      )


   # 3. Validate product status and stock.
   for product_id, quantity in quantities.items():
      product = products[product_id]

      if not product.is_active:
         raise ValidationError(
            f"{product.name} is no longer available."
         )

      if product.stock < quantity:
         raise ValidationError(
            f"Insufficient stock for {product.name}."
            f"Available: {product.stock}."
         )


   # 4. Lock and validate the user's shipping address.
   address = (
      ShippingAddress.objects
      .select_for_update(of=("self",))
      .select_related("zone")
      .filter(
         pk=shipping_address_id,
         user=user,
      ).first()
   )

   if address is None:
      raise ValidationError(
         "Please select a valid delivery address."
      )

   if address.zone is None or not address.zone.is_active:
      raise ValidationError(
         "The selected delivery zone is unavailable."
      )


   # 5. Lock and validate the shipping method.
   shipping_method = (
      ShippingMethod.objects
      .select_for_update()
      .filter(
         pk=shipping_method_id,
         is_active=True,
      )
      .first()
   )

   if shipping_method is None:
      raise ValidationError(
         "Please select an available shipping method."
      )

   if shipping_method.zone_id is None:
      raise ValidationError(
         "The selected shipping method has no delivery zone."
      )

   # Fetch the zone separately instead of joining it
   shipping_zone = shipping_method.zone

   if not shipping_zone.is_active:
      raise ValidationError(
         "The selected delivery zone is unavailable."
      )

   if shipping_method.zone_id != address.zone_id:
      raise ValidationError(
         "The delivery method does not match your address."
      )

   # 6. Validate the payment method.
   ALLOWED_PAYMENT_METHODS = {
      Order.PaymentMethod.COD,
      Order.PaymentMethod.SSLCOMMERZ,
   }

   if payment_method not in ALLOWED_PAYMENT_METHODS:
      raise ValidationError(
         "Unsupported payment method."
      )


   # 7. Calculate merchandise subtotal.
   subtotal = ZERO

   for product_id, quantity in quantities.items():
      product = products[product_id]
      subtotal += money(product.price * quantity)

   subtotal = money(subtotal)

   # 7A. Validate and lock coupon if supplied
   coupon = None
   discount_amount = ZERO
   normalized_coupon_code = ""

   if coupon_code:

      normalized_coupon_code = normalize_coupon_code(
         coupon_code
      )

      try:
         coupon = (
            Coupon.objects
            .select_for_update()
            .get(code=normalized_coupon_code)
         )

      except Coupon.DoesNotExist:
         raise ValidationError(
            "Invalid coupon code."
         )

      validate_coupon_instance(
         coupon=coupon,
         user=user,
         subtotal=subtotal,
      )

      discount_amount = calculate_coupon_discount(
         coupon=coupon,
         subtotal=subtotal,
      )

   discount_amount = money(discount_amount)


   # 8. Get configured tax rate.
   tax_rate_obj = get_default_tax_rate()

   tax_rate = (
      Decimal(str(tax_rate_obj.rate))
      if tax_rate_obj is not None
      else ZERO
   )


   # 9. Calculate tax and create item snapshots.
   item_snapshots = []
   total_tax = ZERO 

   for product_id, quantity in quantities.items():
      product = products[product_id]

      unit_price = money(product.price)
      line_total = money(unit_price * quantity)

      if product.is_taxable:
         item_tax_rate = tax_rate
         line_tax = money(
            line_total * item_tax_rate / Decimal("100")
         )
      else:
         item_tax_rate = ZERO
         line_tax = ZERO

      total_tax += line_tax

      item_snapshots.append({
         "product": product,
         "product_name": product.name,
         "unit_price": unit_price,
         "quantity": quantity,
         "is_taxable": product.is_taxable,
         "tax_rate": item_tax_rate,
         "tax_amount": line_tax,
         "line_total": line_total,
      })

   total_tax = money(total_tax)


   # 10. Calculate shipping on pre-tax merchandise subtotal.
   shipping_result = calculate_shipping_for_subtotal(
      subtotal=subtotal,
      shipping_method=shipping_method,
      shipping_address=address,
   )
   if shipping_result["shipping_method"] is None:
      raise ValidationError(
         "The selcted shipping method is not available "
         "for this delivery address."
      )

   shipping_fee = money(
      shipping_result["shipping_fee"]
   )

   service_fee = ZERO

   # 11. Calculate final total on the server 
   total = money(
      subtotal
      + total_tax
      + shipping_fee
      + service_fee
      - discount_amount
   )


   # 12. Create order and snapshot shipping details.
   order = Order.objects.create(
      user=user,
      payment_method=payment_method,
      status=Order.Status.PENDING,
      payment_status=Order.PaymentStatus.UNPAID,

      shipping_full_name = address.full_name,
      shipping_phone=address.phone,
      shipping_address_line=address.address_line,
      shipping_area=address.area,
      shipping_city_or_district=address.city_or_district,
      shipping_postal_code=address.postal_code,
      shipping_instructions=address.delivery_instructions,

      shipping_zone_name=address.zone.name,
      shipping_method_name=shipping_method.name,
      estimated_delivery_days=shipping_method.estimated_delivery_days,

      subtotal=subtotal,
      tax_amount=total_tax,
      shipping_fee=shipping_fee,
      service_fee=service_fee,

      coupon_code=normalized_coupon_code,
      discount_amount=discount_amount,

      total=total,
   )


   # 13. Create order item snapshots
   OrderItem.objects.bulk_create([
      OrderItem(
         order=order,
         product=snapshot["product"],
         product_name=snapshot["product_name"],
         unit_price=snapshot["unit_price"],
         quantity=snapshot["quantity"],
         is_taxable=snapshot["is_taxable"],
         tax_rate=snapshot["tax_rate"],
         tax_amount=snapshot["tax_amount"],
         line_total=snapshot["line_total"],
      )
      for snapshot in item_snapshots
   ])

   # Generate Invoice after creating OrderItems.
   from invoices.services import create_invoice_from_order

   create_invoice_from_order(
      order=order,
   )


   # 14. Deduct stock after all validations.
   for product_id, quantity in quantities.items():
      product = products[product_id]
      product.stock -= quantity
      product.save(update_fields=["stock"])


   # 15. Record successful coupon usage.
   if coupon is not None:

      CouponUsage.objects.create(
         coupon=coupon,
         user=user,
         order=order,
      )

      coupon.used_count += 1

      coupon.save(
         update_fields=[
            "used_count",
            "updated_at",
         ]
      )

   return order




@transaction.atomic
def create_order_from_cart(
   *,
   user,
   shipping_address_id,
   shipping_method_id,
   payment_method=Order.PaymentMethod.COD,
   coupon_code=None,
):
   """
   Create an order from the user's cart.
   
   Lock Order:
   Cart -> CartItem -> Product
   """

   try:
      cart = (
         Cart.objects
         .select_for_update()
         .get(user=user)
      )
   except Cart.DoesNotExist:
      raise ValidationError("Your cart does not exist.")

   cart_items = list(
      CartItem.objects
      .select_for_update()
      .filter(cart=cart)
      .order_by("pk")
   )

   if not cart_items:
      raise ValidationError("Your cart is empty.")

   order_items = [
      {
         "product_id": item.product_id,
         "quantity": item.quantity,
      }
      for item in cart_items
   ]

   # create_order_from_items() locks Product rows.
   order = create_order_from_items(
      user=user,
      items=order_items,
      shipping_address_id=shipping_address_id,
      shipping_method_id=shipping_method_id,
      payment_method=payment_method,
      coupon_code=coupon_code,
   )

   # Clear only after successful order creation.
   CartItem.objects.filter(
      cart=cart
   ).delete()

   return order 



# Customer can cancel only before shipping.
CUSTOMER_CANCELLABLE_STATUSES = {
   Order.Status.PENDING,
   Order.Status.CONFIRMED,
   Order.Status.PROCESSING,
}

# Admin's allowed status transitions
ALLOWED_STATUS_TRANSITIONS = {
   Order.Status.PENDING: {
      Order.Status.CONFIRMED,
      Order.Status.CANCELLED,
   },
   Order.Status.CONFIRMED: {
      Order.Status.PROCESSING,
      Order.Status.CANCELLED,
   },
   Order.Status.PROCESSING: {
      Order.Status.SHIPPED,
      Order.Status.CANCELLED,
   },
   Order.Status.SHIPPED: {
      Order.Status.DELIVERED,
   },
   Order.Status.DELIVERED: set(),
   Order.Status.CANCELLED: set(),
}



# Restore Order Stock 
def _restore_order_stock(order):

   quantities = {}

   order_items = (
      OrderItem.objects
      .filter(order=order)
      .values_list("product_id", "quantity")
   )

   for product_id, quantity in order_items:
      if product_id is None:
         continue

      quantities[product_id] = (
         quantities.get(product_id, 0) + quantity
      )

   products = {
      product.pk: product 
      for product in (
         Product.objects
         .select_for_update()
         .filter(pk__in=quantities.keys())
         .order_by("pk")
      )
   }

   for product_id, quantity in quantities.items():
      product = products.get(product_id)

      if product is not None:
         product.stock += quantity
         product.save(update_fields=["stock"])



# Update Order Status
@transaction.atomic
def update_order_status(*, order_number, new_status, user):

   """
   Update order status using:
   1. User permission
   2. Allowed status transitions
   3. Database transaction
   """
   if new_status == Order.Status.CANCELLED:
      raise ValidationError(
         "Use directly_cancel_order() to cancel an order."
      )

   if new_status in {
      Order.Status.SHIPPED,
      Order.Status.DELIVERED,
   }:
      required_permission = (
         "orders.update_delivery_status"
      )

   else:
      required_permission = (
         "orders.process_order"
      )

   if not user.has_perm(required_permission):
      raise PermissionDenied(
         "You do not have permission to update this order."
      )


   """
   Update an order status using allowed transitions.
   Intended for Admin-side stastus management.
   """

   try:
      order = (
         Order.objects
         .select_for_update()
         .get(order_number=order_number)
      )
   except Order.DoesNotExist:
      raise ValidationError("Order does not exist.")

   allowed_statuses = ALLOWED_STATUS_TRANSITIONS.get(
      order.status,
      set(),
   )

   if new_status not in allowed_statuses:
      raise ValidationError(
         f"Cannot change order status from "
         f"{order.get_status_display()} to {new_status}."
      )

   order.status = new_status
   order.save(update_fields=["status", "updated_at"])

   return order 



# Cancel Order 
@transaction.atomic
def cancel_order(*, order_number, user):
   """
   Cancel an eligible order belonging to the customer.
   Restore product stock exactly once.
   """

   try:
      order = (
         Order.objects
         .select_for_update()
         .get(
            order_number=order_number,
            user=user,
         )
      )
   except Order.DoesNotExist:
      raise ValidationError(
         "Order not found."
      )

   if order.status not in CUSTOMER_CANCELLABLE_STATUSES:
      raise ValidationError(
         "This order can no longer be cancelled."
      )

   _restore_order_stock(order)

   order.status = Order.Status.CANCELLED
   order.save(update_fields=["status", "updated_at"])

   return order



# Request Order Cancellation
@transaction.atomic
def request_order_cancellation(*, order_number, user, reason):
   """
   Create a customer cancellation request.

   The order is NOT cancancelled here.
   Stock is NOT restored here.
   Admin approval is required.
   """
   # 1. Validate cancellation reason 
   reason = (reason or "").strip()

   if not 5 <= len(reason) <= 1000:
      raise ValidationError(
         "Cancellation reason must be between "
         "5 and 1000 characters."
      )

   # 2. Lock the customer's order 
   try:
      order = (
         Order.objects
         .select_for_update()
         .get(
            order_number=order_number,
            user=user,
         )
      )

   except Order.DoesNotExist:
      raise PermissionDenied(
         "You do not have permission to cancel this order."
      )

   # 3. Check whether the order can be cancelled
   if order.status not in CUSTOMER_CANCELLABLE_STATUSES:
      raise ValidationError(
         "This order is not eligible for cancellation."
      )

   # 4. Prevent duplicate pending requests
   existing_request = OrderCancellation.objects.filter(
      order=order,
      status=OrderCancellation.Status.PENDING,
   ).exists()

   if existing_request:
      raise ValidationError(
         "A cancellation request is already pending for this order."
      )

   # 5. Create Cancellation request
   cancellation = OrderCancellation.objects.create(
      order=order,
      source=OrderCancellation.Source.CUSTOMER_REQUEST,
      status=OrderCancellation.Status.PENDING,
      initiated_by=user,
      reason=reason,
   )

   return cancellation



# Approve Customer Cancellation Request
@transaction.atomic
def approve_order_cancellation(*, cancellation_id, user, admin_note="", customer_message=""):
   """
   Approve a customer's cancellation request.
   Cancel the order and restore stock atomically.
   """
   if not user.has_perm("orders.review_order_cancellation"):
      raise PermissionDenied(
         "You do not have permission to review cancellation requests."
      )

   # Find the related order ID first.
   order_id = (
      OrderCancellation.objects
      .filter(pk=cancellation_id)
      .values_list("order_id", flat=True)
      .first()
   )

   if order_id is None:
      raise ValidationError(
         "Cancellation request does not exist."
      )

   # Always lock order before Cancellation
   order = (
      Order.objects
      .select_for_update()
      .filter(pk=order_id)
      .first()
   )

   if order is None:
      raise ValidationError(
         "Order does not exist."
      )

   cancellation = (
      OrderCancellation.objects
      .select_for_update()
      .get(pk=cancellation_id)
   )

   if cancellation.status != OrderCancellation.Status.PENDING:
      raise ValidationError(
         "This cancellation request has already been reviewed."
      )

   if cancellation.source != OrderCancellation.Source.CUSTOMER_REQUEST:
      raise ValidationError(
         "Only customer cancellation requests can be approved here."
      )

   if order.status not in CUSTOMER_CANCELLABLE_STATUSES:
      raise ValidationError(
         "This order is no longer eligible for cancellation."
      )

   # Restore stock and cancel order 
   _restore_order_stock(order)

   order.status = Order.Status.CANCELLED
   order.save(
      update_fields=["status", "updated_at"],
   )

   # Update cancellation audit record.
   cancellation.status = OrderCancellation.Status.APPROVED
   cancellation.reviewed_by = user
   cancellation.reviewed_at = timezone.now()
   cancellation.admin_note = admin_note.strip()
   cancellation.customer_message = customer_message.strip()

   cancellation.save(
      update_fields=[
         "status",
         "reviewed_by",
         "reviewed_at",
         "admin_note",
         "customer_message",
         "updated_at",
      ]
   )

   return cancellation


# Reject Customer Cancellation Request

@transaction.atomic
def reject_order_cancellation(
   *,
   cancellation_id,
   user,
   admin_note="",
   customer_message="",
):
   """
   Reject a customer's cancellation request.
   The order and product stock remain unchanged.
   """
   if not user.has_perm("orders.review_order_cancellation"):
      raise PermissionDenied(
         "You do not have permission to review cancellation requests."
      )

   order_id = (
      OrderCancellation.objects
      .filter(pk=cancellation_id)
      .values_list("order_id", flat=True)
      .first()
   )

   if order_id is None:
      raise ValidationError(
         "Cancellation request does not exist."
      )

   # Lock order first for consistent locking order 
   order = (
      Order.objects
      .select_for_update()
      .filter(pk=order_id)
      .first()
   )

   if order is None:
      raise ValidationError("Order does not exist.")

   cancellation = (
      OrderCancellation.objects
      .select_for_update()
      .get(pk=cancellation_id)
   )

   if cancellation.status != OrderCancellation.Status.PENDING:
      raise ValidationError(
         "This cancellation request has already been reviewed."
      )

   if cancellation.source != OrderCancellation.Source.CUSTOMER_REQUEST:
      raise ValidationError(
         "This is not a customer cancellation request."
      )

   cancellation.status = OrderCancellation.Status.REJECTED
   cancellation.reviewed_by = user
   cancellation.reviewed_at = timezone.now()
   cancellation.admin_note = admin_note.strip()
   cancellation.customer_message = customer_message.strip()

   cancellation.save(
      update_fields=[
         "status",
         "reviewed_by",
         "reviewed_at",
         "admin_note",
         "customer_message",
         "updated_at",
      ]
   )

   return cancellation



# Direct Admin order cancellation
@transaction.atomic
def directly_cancel_order(
   *,
   order_number,
   user, 
   reason,
   admin_note="",
):
   """
   Allow an authorized admin to cancel an order directly.
   No customer request is required.
   """
   if not user.has_perm("orders.directly_cancel_order"):
      raise PermissionDenied(
         "You do not have permission to directly cancel orders."
      )

   reason = (reason or "").strip()

   if not 5 <= len(reason) <= 1000:
      raise ValidationError(
         "Cancellation reason must be between "
         "5 and 1000 characters."
      )

   # Lock the order 
   try:
      order = (
         Order.objects
         .select_for_update()
         .get(order_number=order_number)
      )

   except Order.DoesNotExist:
      raise ValidationError("Order does not exist.")

   if (
      Order.Status.CANCELLED
      not in ALLOWED_STATUS_TRANSITIONS.get(order.status, set())
   ):
      raise ValidationError(
         "This order cannot be cancelled in its current status."
      )

   # Do not silently override an unresolved customer request.
   pending_request_exists = OrderCancellation.objects.filter(
      order=order,
      status=OrderCancellation.Status.PENDING,
   ).exists()

   if pending_request_exists:
      raise ValidationError(
         "This order has a pending customer cancellation request."
         "Please review that request first."
      )

   # Restore stock and update order status.
   _restore_order_stock(order)

   order.status = Order.Status.CANCELLED
   order.save(
      update_fields=["status", "updated_at"]
   )

   # Create direct admin cancellation audit record.
   cancellation = OrderCancellation.objects.create(
      order=order,
      source=OrderCancellation.Source.ADMIN_DIRECT,
      status=OrderCancellation.Status.COMPLETED,
      initiated_by=user,
      reason=reason,
      reviewed_by=user,
      reviewed_at=timezone.now(),
      admin_note=admin_note.strip(),

   )

   return cancellation







      



   


   





   






