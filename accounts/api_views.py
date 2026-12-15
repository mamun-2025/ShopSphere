

from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import RegistrationSerializer, UserProfileSerializer

class RegistrationAPIView(generics.CreateAPIView):
   serializer_class = RegistrationSerializer
   permission_classes = [AllowAny]


class UserProfileAPIView(generics.RetrieveUpdateAPIView):
   serializer_class = UserProfileSerializer
   permission_classes = [IsAuthenticated]

   http_method_names = ["get", "patch", "head", "options"]

   def get_object(self):
      return self.request.user 