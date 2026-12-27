

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Payment
from .serializers import (
   CustomerPaymentSerializer,
   AdminPaymentSerializer,
)
from .permissions import IsPaymentOwner

# =====================================================
# 1. CUSTOMER PAYMENT LIST API
# =====================================================
class CustomerPaymentListAPIView(generics.ListAPIView):
   """
   Customers can view only their own payments.
   Supports pagination, status filter, method filter, search and ordering.
   """
   serializer_class = CustomerPaymentSerializer
   permission_classes = [IsAuthenticated]

   filter_backends = [
      DjangoFilterBackend,
      SearchFilter,
      OrderingFilter,
   ]

   filterset_fields = [
      "status",
      "method",
   ]

   search_fields = [
      "gateway_transaction_id",
   ]

   ordering_fields = [
      "created_at",
      "updated_at",
      "amount",
      "status",
   ]

   ordering = ["-created_at"]

   def get_queryset(self):

      if getattr(self, "swagger_fake_view", False):
         return Payment.objects.none()
      
      return (
         Payment.objects
         .filter(user=self.request.user)
         .select_related("order")
      )


# =====================================================
# 2. CUSTOMER PAYMENT DETAIL API
# =====================================================
class CustomerPaymentDetailAPIView(generics.RetrieveAPIView):
   """
   Customers can view only their own payment details.
   """
   serializer_class = CustomerPaymentSerializer
   permission_classes = [IsAuthenticated, IsPaymentOwner]

   lookup_field = "payment_reference"
   lookup_url_kwarg = "payment_reference"

   def get_queryset(self):
      return (
         Payment.objects
         .filter(user=self.request.user)
         .select_related("order")
      )


# =====================================================
# 3. ADMIN PAYMENT LIST API
# =====================================================
class AdminPaymentListAPIView(generics.ListAPIView):
   """
   Admin can view all customer payments.
   Supports filtering, searching, ordering, and pagination.
   """
   serializer_class = AdminPaymentSerializer
   permission_classes = [IsAuthenticated, IsAdminUser]

   filter_backends = [
      DjangoFilterBackend,
      SearchFilter,
      OrderingFilter,
   ]

   filterset_fields = [
      "status",
      "method",
      "currency",
   ]

   search_fields = [
      "gateway_transaction_id",
      "user__username",
      "user__email",
   ]

   ordering_fields = [
      "created_at",
      "updated_at",
      "amount",
      "status",
   ]

   ordering = ["-created_at"]

   def get_queryset(self):
      return (
         Payment.objects
         .select_related("user", "order")
         .all()
      )


# =====================================================
# 4. ADMIN PAYMENT DETAIL API
# =====================================================
class AdminPaymentDetailAPIView(generics.RetrieveAPIView):
   """
   Admin can view any payment details.
   """
   serializer_class = AdminPaymentSerializer
   permission_classes = [IsAuthenticated, IsAdminUser]

   lookup_field = "payment_reference"
   lookup_url_kwarg = "payment_reference"

   def get_queryset(self):
      return (
         Payment.objects
         .select_related("user", "order")
         .all()
      )