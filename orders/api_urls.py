

from django.urls import path 
from .api_views import (
   CustomerOrderListAPIView,
   CustomerOrderDetailAPIView,
)

urlpatterns = [
   path(
      "",
      CustomerOrderListAPIView.as_view(),
      name="customer-order-list-api",
   ),
   path(
      "<uuid:order_number>/",
      CustomerOrderDetailAPIView.as_view(),
      name="customer-order-detail-api",
   ),
   
]