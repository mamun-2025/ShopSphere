

from rest_framework import serializers

from .models import Order, OrderItem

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