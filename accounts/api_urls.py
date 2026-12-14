


from django.urls import path 
from rest_framework_simplejwt.views import (
   TokenObtainPairView,
   TokenRefreshView,
)

from .api_views import RegistrationAPIView 

app_name = "accounts_api"

urlpatterns = [
   path(
      "register/",
      RegistrationAPIView.as_view(),
      name="register",
   ),
   path(
      "login/",
      TokenObtainPairView.as_view(),
      name="login",
   ),
   path(
      "token/refresh/",
      TokenRefreshView.as_view(),
      name="token-refresh",
   ),
   
]