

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


"""
ShopSphere — Payment API Endpoints
Base URL: http://127.0.0.1:8000

1. Customer Payment APIs
GET	/api/payments/	                     Customer Payment List
GET	/api/payments/<payment_reference>/	Customer Payment Detail

2. Admin Payment APIs
GET	/api/payments/admin/	                     Admin Payment List
GET	/api/payments/admin/<payment_reference>/	Admin Payment Detail

3. Filtering, Search, Ordering & Pagination
GET /api/payments/?status=success
GET /api/payments/?method=sslcommerz
GET /api/payments/?status=success&method=sslcommerz
GET /api/payments/?page=2

GET /api/payments/admin/?status=success
GET /api/payments/admin/?method=sslcommerz
GET /api/payments/admin/?search=SHOP-
GET /api/payments/admin/?ordering=-created_at
GET /api/payments/admin/?page=2

"""