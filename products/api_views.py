

from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Product
from .serializers import ProductSerializer
from .filters import ProductFilter
from .pagination import ProductPagination 



class IsAdminUserOrReadOnly(BasePermission):
   """
   Allow read-only access to everyone.
   Only staff users can create, update or delete products.
   """
   def has_permission(self, request, view):

      if request.method in SAFE_METHODS:
         return True

      return (
         request.user
         and request.user.is_authenticated
         and request.user.is_staff
      )

class ProductListCreateAPIView(generics.ListCreateAPIView):
   serializer_class = ProductSerializer
   permission_classes = [IsAdminUserOrReadOnly]

   filter_backends = [
      DjangoFilterBackend,
      filters.SearchFilter,
      filters.OrderingFilter,
   ]

   filterset_class = ProductFilter

   search_fields = [
      "name",
      "brand",
      "description",
      "sku",
   ]

   ordering_fields = [
      "name",
      "price",
      "stock",
      "created_at",
      "updated_at",
   ]

   ordering = ["-created_at"]

   pagination_class = ProductPagination
   
   def get_queryset(self):
      queryset = Product.objects.select_related("category")

      if self.request.user.is_authenticated and self.request.user.is_staff:
         return queryset

      return queryset.filter(
         is_active=True,
         category__is_active=True,
      )


class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
   serializer_class = ProductSerializer
   permission_classes = [IsAdminUserOrReadOnly]

   def get_queryset(self):
      queryset = Product.objects.select_related("category")

      if self.request.user.is_authenticated and self.request.user.is_staff:
         return queryset

      return queryset.filter(
         is_active=True,
         category__is_active=True,
      )







      