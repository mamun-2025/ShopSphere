

from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import (
   RegistrationSerializer, 
   UserProfileSerializer,
   PasswordChangeSerializer,
)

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

