

from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import (
   RegistrationSerializer, 
   UserProfileSerializer,
   PasswordChangeSerializer,
)
from drf_spectacular.utils import extend_schema


# User Registration
class RegistrationAPIView(generics.CreateAPIView):
   serializer_class = RegistrationSerializer
   permission_classes = [AllowAny]


# User Profile
class UserProfileAPIView(generics.RetrieveUpdateAPIView):
   serializer_class = UserProfileSerializer
   permission_classes = [IsAuthenticated]

   http_method_names = [
      "get", 
      "patch", 
      "head", 
      "options",
   ]

   def get_object(self):
      return self.request.user 


# User Password Change
@extend_schema(
   tags=["Accounts"],
   summary="Change user password",
   description="Change password for authenticated users.",
   request=PasswordChangeSerializer,
   responses={
      200: {
         "description": "Password changed successfully."
      },
      400: {
         "description": "Invalid password data."
      },
      401: {
         "description": "Authentication required."
      },
   },
)
class UserPasswordChangeAPIView(APIView):
   permission_classes = [IsAuthenticated]

   def post(self, request):
      serializer = PasswordChangeSerializer(
         data=request.data,
         context={"request": request},
      )
      serializer.is_valid(raise_exception=True)

      serializer.save()

      return Response(
         {
            "detail": "Password changed successfully."
         },
         status=status.HTTP_200_OK,
      )

