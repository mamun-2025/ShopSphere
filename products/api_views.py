

from rest_framework import generics
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Product
from .serializers import ProductSerializer


class IsAdminUserOrReadOnly(BasePermission):
   """
   Allow public read access.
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







      