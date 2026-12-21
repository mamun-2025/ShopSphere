

from rest_framework import serializers

from .models import OrderItem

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

      