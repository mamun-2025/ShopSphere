

from django.urls import path 

from .api_views import (
   CartDetailView,
   CartItemCreateView,
   CartItemUpdateView,
   CartItemDeleteView,
   CartValidateView,
)

app_name = "carts_api"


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



"""
GET	/api/cart/	Cart details
POST	/api/cart/items/	Add item
PATCH	/api/cart/items/1/	Update quantity
DELETE	/api/cart/items/1/delete/	Remove item
GET	/api/cart/validate/	Validate cart

"""