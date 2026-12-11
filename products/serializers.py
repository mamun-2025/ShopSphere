

from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

   class Meta:
      model = Product

      fields = [
         "id",
         "name",
         "slug",
         "category",
         "brand",
         "description",
         "sku",
         "price",
         "stock",
         "image",
         "manual",
         "is_active",
         "is_taxable",
         "created_at",
         "updated_at",
      ]

      read_only_fields = [
         "id",
         "created_at",
         "updated_at",
      ]


   def validate_name(self, value):
      if not value.strip():
         raise serializers.ValidationError(
            "Product name cannot be empty"
         )

      return value

   


