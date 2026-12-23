

from django.urls import path 
from .api_views import (
   CustomerOrderListAPIView,
   CustomerOrderDetailAPIView,
   CheckoutAPIView,
   CustomerOrderCancellationAPIView,
   CustomerCancellationDetailAPIView,

)

urlpatterns = [
   path(
      "",
      CustomerOrderListAPIView.as_view(),
      name="customer-order-list-api",
   ),
   path(
         "checkout/",
         CheckoutAPIView.as_view(),
         name="checkout",
      ),
   path(
      "<uuid:order_number>/cancel/",
      CustomerOrderCancellationAPIView.as_view(),
      name="customer-order-cancellation", 
   ),
   path(
      "<uuid:order_number>/cancellation/",
      CustomerCancellationDetailAPIView.as_view(),
      name="customer-cancellation-detail",
   ),
   path(
      "<uuid:order_number>/",
      CustomerOrderDetailAPIView.as_view(),
      name="customer-order-detail-api",
   ),

   

]