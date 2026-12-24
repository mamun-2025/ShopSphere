

from rest_framework import serializers

from .models import Order, OrderItem, OrderCancellation

# OrderItem Serializer
class OrderItemSerializer(serializers.ModelSerializer):
   product_id = serializers.IntegerField(
      read_only=True,
      allow_null=True,
   )

   class Meta:
      model=OrderItem

      fields = [
         "id",
         "product_id",
         "product_name",
         "unit_price",
         "quantity",
         "is_taxable",
         "tax_rate",
         "tax_amount",
         "line_total",
      ]

      read_only_fields = fields


# Order Cancellation Serializer
class OrderCancellationSerializer(serializers.ModelSerializer):

   order_number = serializers.UUIDField(
      source="order.order_number",
      read_only=True,
   )

   initiated_by_id = serializers.IntegerField(
      read_only=True,
      allow_null=True,
   )

   reviewed_by_id = serializers.IntegerField(
      read_only=True,
      allow_null=True,
   )

   source_display = serializers.CharField(
      source="get_source_display",
      read_only=True,
   )

   status_display = serializers.CharField(
      source="get_status_display",
      read_only=True,
   )

   class Meta:
      model = OrderCancellation

      fields = [
         "id",
         "order_number",
         "source",
         "source_display",
         "status",
         "status_display",
         "initiated_by_id",
         "reason",
         "reviewed_by_id",
         "reviewed_at",
         "customer_message",
         "created_at",
         "updated_at",
      ]

      read_only_fields = fields


# Order Serializer 
class OrderSerializer(serializers.ModelSerializer):

   items = OrderItemSerializer(
      many=True,
      read_only=True,
   )

   user_id = serializers.IntegerField(
      read_only=True,
   )

   status_display = serializers.CharField(
      source="get_status_display",
      read_only=True,
   )

   payment_method_display = serializers.CharField(
      source="get_payment_method_display",
      read_only=True,
   )

   payment_status_display = serializers.CharField(
      source="get_payment_status_display",
      read_only=True,
   )

   class Meta:
      model = Order

      fields = [
         "id",
         "order_number",
         "user_id",

         # Order Status
         "status",
         "status_display",

         # Payment Information
         "payment_method",
         "payment_method_display",
         "payment_status",
         "payment_status_display",

         # Shipping snapshot
         "shipping_full_name",
         "shipping_phone",
         "shipping_address_line",
         "shipping_area",
         "shipping_city_or_district",
         "shipping_postal_code",
         "shipping_instructions",
         "shipping_zone_name",
         "shipping_method_name",
         "estimated_delivery_days",

         # Financial Information
         "subtotal",
         "coupon_code",
         "discount_amount",
         "tax_amount",
         "shipping_fee",
         "service_fee",
         "total",

         # Nested order items
         "items",

         # Timestamps
         "created_at",
         "updated_at",
      ]

      read_only_fields = fields


# Customer Order Detail Serializer 
class CustomerOrderDetailSerializer(OrderSerializer):

   cancellations = OrderCancellationSerializer(
      many=True,
      read_only=True,
   )

   class Meta(OrderSerializer.Meta):
      model = Order 
      fields = OrderSerializer.Meta.fields + [
         "cancellations",
      ]


# Checkout Serializer
class CheckoutSerializer(serializers.Serializer):

   shipping_address_id = serializers.IntegerField(
      min_value=1,
      required=True,
   )

   shipping_method_id = serializers.IntegerField(
      min_value=1,
      required=True,
   )

   payment_method = serializers.ChoiceField(
      choices=[
         Order.PaymentMethod.COD,
         Order.PaymentMethod.SSLCOMMERZ,
      ],
      required=True,
   )

   coupon_code = serializers.CharField(
      max_length=50,
      required=False,
      allow_blank=True,
      allow_null=True,
   )


# Customer Cancellation Request Serializer
class CustomerCancellationRequestSerializer(serializers.Serializer):

   reason = serializers.CharField(
      min_length=5,
      max_length=1000,
      required=True,
      trim_whitespace=True,
   )



# Admin Order Serializer
class AdminOrderSerializer(serializers.ModelSerializer):

   user_id = serializers.IntegerField(
      read_only=True,
   )

   user_email = serializers.EmailField(
      source="user.email",
      read_only=True,
   )

   items = OrderItemSerializer(
      many=True,
      read_only=True,
   )

   cancellations = OrderCancellationSerializer(
      many=True,
      read_only=True,
   )

   status_display = serializers.CharField(
      source="get_status_display",
      read_only=True,
   )

   payment_method_display = serializers.CharField(
      source="get_payment_method_display",
      read_only=True,
   )

   payment_status_display = serializers.CharField(
      source="get_payment_status_display",
      read_only=True,
   )

   class Meta:
      model = Order

      fields = [
         "id",
         "order_number",

         # Customer Information
         "user_id",
         "user_email",

         # Order Status
         "status",
         "status_display",

         # Payment information 
         "payment_method",
         "payment_method_display",
         "payment_status",
         "payment_status_display",

         # Shipping Information
         "shipping_full_name",
         "shipping_phone",
         "shipping_address_line",
         "shipping_area",
         "shipping_city_or_district",
         "shipping_postal_code",
         "shipping_instructions",
         "shipping_zone_name",
         "shipping_method_name",
         "estimated_delivery_days",

         # Financial Information
         "subtotal",
         "coupon_code",
         "discount_amount",
         "tax_amount",
         "shipping_fee",
         "service_fee",
         "total",

         # Realated Objects
         "items",
         "cancellations",

         # Timestamps
         "created_at",
         "updated_at",
         
      ]

      read_only_fields = fields



# Admin Order Status Serializer
class AdminOrderStatusSerializer(serializers.Serializer):

   status = serializers.ChoiceField(
      choices=Order.Status.choices,
      required=True,
   )


# Admin Order Cancellation Serializer
class AdminOrderCancellationSerializer(serializers.ModelSerializer):

   order_number = serializers.UUIDField(
      source="order.order_number",
      read_only=True,
   )

   customer_id = serializers.IntegerField(
      source="order.user_id",
      read_only=True,
   )

   customer_email = serializers.EmailField(
      source="order.user.email",
      read_only=True,
   )

   initiated_by_id = serializers.IntegerField(
      read_only=True,
      allow_null=True,
   )

   reviewed_by_id = serializers.IntegerField(
      read_only=True,
      allow_null=True,
   )

   source_display = serializers.CharField(
      source="get_source_display",
      read_only=True,
   )

   status_display = serializers.CharField(
      source="get_status_display",
      read_only=True,
   )

   class Meta:
      model = OrderCancellation

      fields = [
         "id",

         # Order Information
         "order_number",
         "customer_id",
         "customer_email",

         # Cancellation Inforamtion
         "source",
         "source_display",
         "status",
         "status_display",
         "reason",

         # Review Information
         "initiated_by_id",
         "reviewed_by_id",
         "reviewed_at",
         "admin_note",
         "customer_message",

         # Timestamps 
         "created_at",
         "updated_at",

      ]

      read_only_fields = fields



# Cancellation Reveiw Serializer
class CancellationReviewSerializer(serializers.Serializer):

   admin_note = serializers.CharField(
      max_length=1000,
      required=True,
      allow_blank=True,
      allow_null=True,
   )

   customer_message = serializers.CharField(
      max_length=1000,
      required=True,
      trim_whitespace=True,
   )


# Admin Direct Cancellation Serializer
class AdminDirectCancellationSerializer(serializers.Serializer):

   reason = serializers.CharField(
      min_length=5,
      max_length=1000,
      required=True,
      trim_whitespace=True,
   )

   admin_note = serializers.CharField(
      max_length=1000,
      required=False,
      allow_blank=True,
      allow_null=True,
   )






