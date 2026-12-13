

from rest_framework import serializers
from django.utils.text import slugify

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


   # Field-level validation(name)
   def validate_name(self, value):
      value = value.strip()

      if not value:
         raise serializers.ValidationError(
            "Product name cannot be empty."
         )

      if len(value) > 100:
         raise serializers.ValidationError(
            "Product name cannot exceed 100 characters."
         )

      return value

   # Field-level validation(sku)
   def validate_sku(self, value):
      value = value.strip().upper()

      if not value:
         raise serializers.ValidationError(
            "SKU cannot be empty."
         )

      if " " in value:
         raise serializers.ValidationError(
            "SKU cannot contain spaces."
         )

      return value 

   # Field-level validation(slug)
   def validate_slug(self, value):
      value = slugify(value)

      if len(value) > 220:
         raise serializers.ValidationError(
            "Slug cannot exceed 220 characters."
         )

      return value 


   # Field-level validation(price)
   def validate_price(self, value):
      if value < 0:
         raise serializers.ValidationError(
            "Product price cannot be negative."
         )

      return value 

   # Field-level validation(stock)
   def validate_stock(self, value):
      if value < 0:
         raise serializers.ValidationError(
            "Stock cannot be negative."
         )   

      return value 

   # Field-level validation(category)
   def validate_category(self, value):
      if not value.is_actve:
         raise serializers.ValidationError(
            "Products cannot be assigned to an inactive category."
         )

      return value


   # Object-level validation
   def validate(self, attrs):
      category = attrs.get(
         "category",
         getattr(self.instance, "category", None)
      )

      is_active = attrs.get(
         "is_active",
         getattr(self.instance, "is_active", True)
      )

      if is_active and category and not category.is_active:
         raise serializers.ValidationError({
            "category": (
               "An active product must belong to "
               "an active category."
            )
         })

      return attrs
   

   
   


