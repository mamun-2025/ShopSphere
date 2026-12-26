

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
      "<slug:slug>/",
      ProductDetailAPIView.as_view(),
      name="product-detail",
   ),
]


"""
Final endpoints:

GET	/api/products/	Public
POST	/api/products/	Staff
GET	/api/products/{slug}/	Public
PUT	/api/products/{slug}/	Staff
PATCH	/api/products/{slug}/	Staff
DELETE	/api/products/{slug}/	Staff

GET http://127.0.0.1:8000/api/products/?category=1
GET http://127.0.0.1:8000/api/products/?min_price=1000
GET http://127.0.0.1:8000/api/products/?max_price=50000
GET http://127.0.0.1:8000/api/products/?min_price=1000&max_price=50000
GET http://127.0.0.1:8000/api/products/?search=techlearn
GET http://127.0.0.1:8000/api/products/?search=keyboard
GET http://127.0.0.1:8000/api/products/?search=CLO-TS-001
GET http://127.0.0.1:8000/api/products/?search=educational
GET http://127.0.0.1:8000/api/products/?ordering=name
GET http://127.0.0.1:8000/api/products/?ordering=price
GET http://127.0.0.1:8000/api/products/?ordering=-price
GET http://127.0.0.1:8000/api/products/?ordering=-stock
GET http://127.0.0.1:8000/api/products/?ordering=-created_at
GET http://127.0.0.1:8000/api/products/?page=1
GET http://127.0.0.1:8000/api/products/?search=keyboard&category=1&min_price=500&max_price=5000&ordering=-price&page=1&page_size=10

"""