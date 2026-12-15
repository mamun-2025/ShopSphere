

from rest_framework import generics

from .models import Category
from .serializers import CategorySerializer 
from .permissions import IsAdminUserOrReadOnly


class CategoryListCreateAPIView(generics.ListCreateAPIView):
   serializer_class = CategorySerializer
   permission_classes = IsAdminUserOrReadOnly

   def get_queryset(self):
      queryset = Category.objects.all()

      user = self.request.user 

      if not (user.is_authenticated and user.is_staff):
         queryset = queryset.filter(is_active=True)

      return queryset


class CategoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
   serializer_class = CategorySerializer
   permission_classes = [
      IsAdminUserOrReadOnly,
   ]

   def get_queryset(self):
      queryset = Category.objects.all()

      user = self.request.user 

      if not (user.is_authenticated and user.is_staff):
         queryset = queryset.filter(is_active=True)

      return queryset
   