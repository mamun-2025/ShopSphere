
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Order
from .serializers import (
   OrderSerializer,
   OrderItemSerializer,
   CheckoutSerializer,
   CustomerCancellationRequestSerializer,
   CancellationReviewSerializer,
   AdminDirectCancellationSerializer,
   OrderCancellationSerializer,
   AdminOrderSerializer,
   AdminOrderStatusSerializer,
   AdminOrderCancellationSerializer,
)


class CustomerOrderListAPIView(generics.ListAPIView):
   serializer_class = OrderSerializer
   permission_classes = [IsAuthenticated]

   def get_queryset(self):
      return (
         Order.objects
         .filter(user=self.request.user)
         .prefetch_related("items")
         .order_by("-created_at")
      )


class CustomerOrderDetailAPIView(generics.RetrieveAPIView):
   serializer_class = OrderSerializer
   permission_classes = [IsAuthenticated]

   lookup_field = "order_number"
   lookup_url_kwarg = "order_number"

   def get_queryset(self):
      return (
         Order.objects
         .filter(user=self.request.user)
         .prefetch_related("items")
      )