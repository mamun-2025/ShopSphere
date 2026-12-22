
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Order
from .serializers import OrderSerializer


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