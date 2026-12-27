
from rest_framework import serializers

from .models import Cart, CartItem
from products.models import Product 


class CartItemSerializer(serializers.ModelSerializer):

   product_id = serializers.IntegerField(
      source="product.id",
      read_only=True,
   )

   product_name = serializers.CharField(
      source="product.name",
      read_only=True,
   )

   unit_price = serializers.DecimalField(
      source="product.price",
      max_digits=12,
      decimal_places=2,
      read_only=True,
   )

   line_total = serializers.DecimalField(
      max_digits=12,
      decimal_places=2,
      read_only=True,
   )

   class Meta:

      model = CartItem

      fields = [
         "id",
         "product_id",
         "product_name",
         "unit_price",
         "quantity",
         "line_total",
         "created_at",
      ]

      read_only_fields = fields


class CartSerializer(serializers.ModelSerializer):

   items = CartItemSerializer(
      many=True,
      read_only=True,
   )

   subtotal = serializers.DecimalField(
      max_digits=12,
      decimal_places=2,
      read_only=True,
   )

   total_items = serializers.SerializerMethodField()

   stock_issues = serializers.SerializerMethodField()

   class Meta:

      model = Cart 

      fields = [
         "id",
         "items",
         "subtotal",
         "total_items",
         "stock_issues",
         "created_at",
         "updated_at",
      ]

      read_only_fields = fields

   def get_total_items(self, obj) -> int:

      return sum(
         item.quantity 
         for item in obj.items.all()
      )

   def get_stock_issues(self, obj) -> list[str]:
      return obj.get_stock_issues()


class AddCartItemSerializer(serializers.Serializer):

   product_id = serializers.IntegerField(
      min_value=1
   )

   quantity = serializers.IntegerField(
      min_value=1,
      default=1,
   )

   def validate_product_id(self, value):

      try:
         product = Product.objects.get(pk=value)

      except Product.DoesNotExist:
         raise serializers.ValidationError(
            "Product does not exist."
         )

      if not product.is_active:
         raise serializers.ValidationError(
            "This product is currently unavailable."
         )

      return value


class UpdateCartItemSerializer(serializers.Serializer):
   quantity = serializers.IntegerField(
      min_value=1,
   )





