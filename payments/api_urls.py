

from django.urls import path

from .api_views import (
   CustomerPaymentListAPIView,
   CustomerPaymentDetailAPIView,
   AdminPaymentListAPIView,
   AdminPaymentDetailAPIView,
)

urlpatterns = [
   # Customer Payment APIs
   path(
      "",
      CustomerPaymentListAPIView.as_view(),
      name="customer-payment-list",
   ),
   path(
      "<uuid:payment_reference>/",
      CustomerPaymentDetailAPIView.as_view(),   
      name="customer-payment-detail",
   ),

   # Admin Payment APIs
   path(
      "admin/",
      AdminPaymentListAPIView.as_view(),
      name="admin-payment-list",
   ),
   path(
      "admin/<uuid:payment_reference>/",
      AdminPaymentDetailAPIView.as_view(),
      name="admin-payment-detail",
   ),

]