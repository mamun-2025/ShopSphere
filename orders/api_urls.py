

from django.urls import path 
from .api_views import CustomerOrderListAPIView

urlpatterns = [
   path(
      "",
      CustomerOrderListAPIView.as_view(),
      name="customer-order-list-api",
   ),
]