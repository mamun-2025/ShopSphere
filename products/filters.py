
import django_filters

from .models import Product


class ProductFilter(django_filters.FilterSet):
   
   category = django_filters.NumberFilter(
      field_name="category_id",
      lookup_expr="exact",
   )

   min_price = django_filters.NumberFilter(
      field_name="price",
      lookup_expr="gte",
   )

   max_price = django_filters.NumberFilter(
      field_name="price",
      lookup_expr="lte",
   )

   class Meta:
      model = Product
      fields = []



