

from django.urls import path 
from .api_views import ProductListCreateAPIView, ProductDetailAPIView

app_name = "products_api"

urlpatterns = [
   path(
      "",
      ProductListCreateAPIView.as_view(),
      name="product-list-create",
   ),
   path(
      "<int:pk>/",
      ProductDetailAPIView.as_view(),
      name="product-detail",
   ),
]