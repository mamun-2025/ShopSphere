

from django.urls import path 
from .api_views import CategoryListCreateAPIView, CategoryDetailAPIView

app_name = "categories_api"

urlpatterns = [
   path(
      "",
      CategoryListCreateAPIView.as_view(),
      name="category-list-create",
   ),
   path(
      "<int:pk>/",
      CategoryDetailAPIView.as_view(),
      name="category-detail",
   ),

]