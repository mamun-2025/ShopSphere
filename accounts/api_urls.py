


from django.urls import path 
from rest_framework_simplejwt.views import (
   TokenObtainPairView,
   TokenRefreshView,
)

from .api_views import (
   RegistrationAPIView, 
   UserProfileAPIView,
   UserPasswordChangeAPIView,
)

app_name = "accounts_api"

urlpatterns = [
   # Registration
   path(
      "register/",
      RegistrationAPIView.as_view(),
      name="register",
   ),

   # JWT login
   path(
      "token/",
      TokenObtainPairView.as_view(),
      name="token-obtain-pair",
   ),

   # JWT Refresh
   path(
      "token/refresh/",
      TokenRefreshView.as_view(),
      name="token-refresh",
   ),

   # User Profile
   path(
      "profile/",
      UserProfileAPIView.as_view(),
      name="profile",
   ),

   # Password Change
   path(
      "change-password/",
      UserPasswordChangeAPIView.as_view(),
      name="change-password",
   ),

]


"""
যদি project-level URL-এ api/accounts/ prefix ব্যবহার করো, 
তাহলে final endpoints হবে:

01	POST	/api/accounts/register/
02	GET	/api/accounts/profile/
03	PATCH	/api/accounts/profile/
04	POST	/api/accounts/change-password/
05	POST	/api/accounts/token/
06	POST	/api/accounts/token/refresh/

"""