
import uuid

from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


# =====================================================
# Order Model
# =====================================================
class Order(models.Model):

   class Status(models.TextChoices):
      PENDING = "pending", "Pending"
      CONFIRMED = "confirmed", "Confirmed"
      PROCESSING = "processing", "Processing"
      SHIPPED = "shipped", "Shipped"
      DELIVERED = "delivered", "Delivered"
      CANCELLED = "cancelled", "Cancelled"

   class PaymentMethod(models.TextChoices):
      COD = "cod", "Cash on Delivery"
      SSLCOMMERZ = "sslcommerz", "SSLCommerz"

   class PaymentStatus(models.TextChoices):
      UNPAID = "unpaid", "Unpaid"
      PAID = "paid", "Paid"
      REFUNDED = "refunded", "Refunded"

   order_number = models.UUIDField(
      default=uuid.uuid4,
      unique=True,
      editable=False,
   )

   user = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.PROTECT,
      related_name="orders",
   )

   status = models.CharField(
      max_length=20,
      choices=Status.choices,
      default=Status.PENDING,
   )

   payment_method = models.CharField(
      max_length=20,
      choices=PaymentMethod.choices,
      default=PaymentMethod.COD,
   )

   payment_status = models.CharField(
      max_length=20,
      choices=PaymentStatus.choices,
      default=PaymentStatus.UNPAID,
   )

   # Delivery address snapshot: preserves the address at checkout.
   shipping_full_name = models.CharField(max_length=150)
   shipping_phone = models.CharField(max_length=20)
   shipping_address_line = models.CharField(max_length=255)
   shipping_area = models.CharField(max_length=100)
   shipping_city_or_district = models.CharField(max_length=100)

   shipping_postal_code = models.CharField(
      max_length=20, 
      blank=True,
   )

   shipping_instructions = models.CharField(
      max_length=255,
      blank=True,
   )

   shipping_zone_name = models.CharField(
      max_length=100,
      blank=True,
      default="",
   )
   
   shipping_method_name = models.CharField(max_length=100)

   estimated_delivery_days = models.PositiveSmallIntegerField(
      default=3,
   )

   subtotal = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      validators=[
         MinValueValidator(0)
      ],
   )

   coupon_code = models.CharField(
      max_length=50,
      blank=True,
      default="",
   )

   discount_amount = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0),
      ],
   )

   tax_amount = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0)
      ],
   )

   shipping_fee = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0)
      ],   
   )

   service_fee = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0)
      ],
   )

   total = models.DecimalField(
      max_digits=12,
      decimal_places=2, 
      validators=[
         MinValueValidator(0)
      ],
   )

   created_at = models.DateTimeField(auto_now_add=True)

   updated_at = models.DateTimeField(auto_now=True)

   class Meta:
      ordering = ["-created_at"]

      constraints = [
         models.CheckConstraint(
            condition=models.Q(subtotal__gte=0),
            name="order_subtotal_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(discount_amount__gte=0),
            name="order_discount_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(tax_amount__gte=0),
            name="order_tax_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(shipping_fee__gte=0),
            name="order_shipping_nonnegative",
         ),     
         models.CheckConstraint(
            condition=models.Q(service_fee__gte=0),
            name="order_service_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(total__gte=0),
            name="order_total_nonnegative",
         ),

      ]

      permissions = [
         ("process_order", "Can process orders"),
         ("update_delivery_status", "Can update delivery status"),
         ("cancel_order", "Can cancel orders"),
      ]

   def __str__(self):
      return f"Order {self.order_number}"


   
# =====================================================
# OrderItem Model
# =====================================================
class OrderItem(models.Model):
   order = models.ForeignKey(
      Order,
      on_delete=models.CASCADE,
      related_name="items",
   )

   # Keep the order even if the original product is deleted.
   product = models.ForeignKey(
      "products.Product",
      on_delete=models.SET_NULL,
      null=True,
      blank=True,
      related_name="order_items",
   )

   product_name = models.CharField(max_length=255)

   unit_price = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      validators=[MinValueValidator(0)],
   )

   quantity = models.PositiveIntegerField(
      validators=[
         MinValueValidator(1)
      ],
   )

   is_taxable = models.BooleanField(
      default=True,
   )

   tax_rate = models.DecimalField(
      max_digits=5,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0),
         MaxValueValidator(100),
      ],
   )

   tax_amount = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      default=0,
      validators=[
         MinValueValidator(0),
      ],
   )

   line_total = models.DecimalField(
      max_digits=12,
      decimal_places=2,
      validators=[
         MinValueValidator(0)
      ],
   )

   class Meta:
      ordering = ["id"]

      constraints = [
         models.CheckConstraint(
            condition=models.Q(unit_price__gte=0),
            name="order_item_price_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(quantity__gte=1),
            name="order_item_quantity_positive",
         ),
         models.CheckConstraint(
            condition=models.Q(
               tax_rate__gte=0, 
               tax_rate__lte=100
            ),
            name="order_item_tax_rate_valid",
         ),
         models.CheckConstraint(
            condition=models.Q(tax_amount__gte=0),
            name="order_item_tax_nonnegative",
         ),
         models.CheckConstraint(
            condition=models.Q(line_total__gte=0),
            name="order_item_total_nonnegative",
         ),

      ]

   def __str__(self):
      return f"{self.product_name} X {self.quantity}"



# =====================================================
# OrderCancellation Model
# =====================================================
class OrderCancellation(models.Model):

   class Source(models.TextChoices):
      CUSTOMER_REQUEST = "CUSTOMER_REQUEST", "Customer Request"
      ADMIN_DIRECT = "ADMIN_DIRECT", "Direct Admin Cancellation"

   class Status(models.TextChoices):
      PENDING = "PENDING", "Pending"
      APPROVED = "APPROVED", "Approved"
      REJECTED = "REJECTED", "Rejected"
      COMPLETED = "COMPLETED", "Completed"

   order = models.ForeignKey(
      Order,
      on_delete=models.PROTECT,
      related_name="cancellations",
   )

   source = models.CharField(
      max_length=20,
      choices=Source.choices,
   )

   status = models.CharField(
      max_length=10,
      choices=Status.choices,
      default=Status.PENDING,
   )

   initiated_by = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.SET_NULL,
      null=True,
      blank=True,
      related_name="initiated_order_cancellations",
   )

   reason = models.TextField()

   reviewed_by = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.SET_NULL,
      null=True,
      blank=True,
      related_name="reviewed_order_cancellations",
   )

   reviewed_at = models.DateTimeField(
      null=True,
      blank=True,
   )

   admin_note = models.TextField(blank=True)

   customer_message = models.TextField(
      blank=True,
      null=True,
   )

   created_at = models.DateTimeField(auto_now_add=True)

   updated_at = models.DateTimeField(auto_now=True)

   class Meta:
      ordering = ["-created_at"]

      permissions = [
         (
            "review_order_cancellation", 
            "Can review order cancellation requests.",
         ),
         (
            "directly_cancel_order", 
            "Can directly cancel orders",
         ),
      ]

      constraints = [
         models.UniqueConstraint(
            fields=["order"],
            condition=models.Q(status="PENDING"),
            name="unique_pending_order_cancellation",
         ),
      ]

      indexes = [
         models.Index(
            fields=["order", "status"],
            name="order_cancel_status_idx",
         ),
         models.Index(
            fields=["status", "created_at"],
            name="cancel_status_created_idx",
         ),
      ]

   def __str__(self):
      return (
         f"Cancellation for Order {self.order.order_number} "
         f"({self.status})"
      )



