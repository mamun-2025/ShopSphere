

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category 
from .serializers import CategorySerializer
from .permissions import IsAdminUserOrReadOnly


class CategoryViewSet(viewsets.ModelViewSet):

   serializer_class = CategorySerializer
   permission_classes = [IsAdminUserOrReadOnly]

   def get_queryset(self):

      queryset = Category.objects.all()

      user = self.request.user 

      if not (user.is_authenticated and user.is_staff):
         queryset = queryset.filter(is_active=True)

      return queryset

   @action(
      detail=False,
      methods=["get"],
      url_path="active",
   )
   def active_categories(self, request):

      queryset = Category.objects.filter(is_active=True)

      serializer =  self.get_serializer(
         queryset,
         many=True,
      )

      return Response(serializer.data)


   
























"""
from rest_framework import generics

from .models import Category
from .serializers import CategorySerializer 
from .permissions import IsAdminUserOrReadOnly


class CategoryListCreateAPIView(generics.ListCreateAPIView):
   serializer_class = CategorySerializer
   permission_classes = [IsAdminUserOrReadOnly]

   def get_queryset(self):
      queryset = Category.objects.all()

      user = self.request.user 

      if not (user.is_authenticated and user.is_staff):
         queryset = queryset.filter(is_active=True)

      return queryset


class CategoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
   serializer_class = CategorySerializer
   permission_classes = [IsAdminUserOrReadOnly]

   def get_queryset(self):
      queryset = Category.objects.all()

      user = self.request.user 

      if not (user.is_authenticated and user.is_staff):
         queryset = queryset.filter(is_active=True)

      return queryset

"""