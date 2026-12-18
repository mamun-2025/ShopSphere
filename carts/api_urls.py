

from django.urls import path 

from .api_views import (
   CartDetailView,
   CartItemCreateView,
   CartItemUpdateView,
   CartItemDeleteView,
   CartValidateView,
)

urlpatterns = [
   path(
      "",
      CartDetailView.as_view(),
      name="cart-detail",
   ),
   path(
      "items/",
      CartItemCreateView.as_view(),
      name="cart-item-create",
   ),
   path(
      "items/<int:pk>/",
      CartItemUpdateView.as_view(),
      name="cart-item-update",
   ),
   path(
      "items/<int:pk>/delete/",
      CartItemDeleteView.as_view(),
      name="cart-item-delete",
   ),
   path(
      "validate/",
      CartValidateView.as_view(),
      name="cart-validate",
   ),

]