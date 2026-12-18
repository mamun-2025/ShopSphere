

from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from products.models import Product
from .models import Cart, CartItem
from .serializers import CartSerializer, AddCartItemSerializer, UpdateCartItemSerializer

from .permissions import IsCartOwner

class CartDetailView(APIView):
   permission_classes = [IsAuthenticated]

   def get(self, request):
      cart, created = Cart.objects.get_or_create(
         user=request.user 
      )

      cart = (
         Cart.objects
         .prefetch_related("items__product")
         .get(pk=cart.pk)
      )

      serializer = CartSerializer(cart)

      return Response(
         serializer.data,
         status=status.HTTP_200_OK,
      )


class CartItemCreateView(APIView):
   permission_classes = [IsAuthenticated]

   def post(self, request):
      serializer = AddCartItemSerializer(data=request.data)
      serializer.is_valid(raise_exception=True)

      product_id = serializer.validated_data["product_id"]
      quantity = serializer.validated_data["quantity"]

      with transaction.atomic():
         product = get_object_or_404(
            Product.objects.select_for_update(),
            pk=product_id,
            is_active=True,
         )

         cart, created = Cart.objects.get_or_create(
            user=request.user
         )

         cart = Cart.objects.select_for_update().get(
            pk=cart.pk
         )

         cart_item = (
            CartItem.objects
            .select_for_update()
            .filter(cart=cart, product=product)
            .first()
         )

         new_quantity = quantity

         if cart_item:
            new_quantity += cart_item.quantity

         if product.stock < new_quantity:
            raise ValidationError({
               "quantity": (
                  f"Only {product.stock} item(s) "
                  "are currenlty available."
               )
            })

         if cart_item:
            cart_item.quantity = new_quantity
            cart_item.save(update_fields=["quantity"])

         else:
            CartItem.objects.create(
               cart=cart,
               product=product,
               quantity=new_quantity,
            )

      cart = (
         Cart.objects
         .prefetch_related('items__product')
         .get(pk=cart.pk)
      )

      return Response(
         CartSerializer(cart).data,
         status=status.HTTP_201_CREATED,
      )


class CartItemUpdateView(APIView):
   permission_classes = [IsAuthenticated, IsCartOwner]

   def patch(self, request, pk):
      serializer = UpdateCartItemSerializer(data=request.data)
      serializer.is_valid(raise_exception=True)

      quantity = serializer.validated_data["quantity"]

      with transaction.atomic():
         cart_item = get_object_or_404(
            CartItem.objects
            .select_related("cart", "product")
            .select_for_update(),
            pk=pk,
            cart__user=request.user,
         )

         self.check_object_permissions(request, cart_item)

         product = Product.objects.select_for_update().get(
            pk=cart_item.product_id
         )

         if not product.is_active:
            raise ValidationError({
               "product": "This product is unavailable."
            })

         if quantity > product.stock:
            raise ValidationError({
               "quantity": (
                  f"Only {product.stock} items(s) "
                  "are currently available."
               )
            })

         cart_item.quantity = quantity
         cart_item.save(update_fields=["quantity"])

         cart_id = cart_item.cart_id 

      cart = (
         Cart.objects
         .prefetch_related("items__product")
         .get(pk=cart_id)
      )

      return Response(
         CartSerializer(cart).data,
         status=status.HTTP_200_OK,
      )


class CartItemDeleteView(APIView):
   permission_classes = [IsAuthenticated, IsCartOwner]

   def delete(self, request, pk):
      with transaction.atomic():

         cart_item = get_object_or_404(
            CartItem.objects
            .select_related("cart")
            .select_for_update(),
            pk=pk,
            cart__user=request.user,
         )

         self.check_object_permissions(request, cart_item)

         cart_id = cart_item.cart_id 
         cart_item.delete()


      cart = (
         Cart.objects
         .prefetch_related("items__product")
         .get(pk=cart_id)
      )

      return Response(
         CartSerializer(cart).data,
         status=status.HTTP_200_OK,
      )


class CartValidateView(APIView):
   permission_classes = [IsAuthenticated]

   def get(self, request):
      try:
         cart = (
            Cart.objects
            .prefetch_related("items__product")
            .get(user=request.user)
         )

      except Cart.DoesNotExist:
         return Response(
            {
               "valid": True,
               "message": "Your cart is empty.",
               "issues": [],
            },
            status=status.HTTP_200_OK,
         )

      issues = cart.get_stock_issues()

      return Response(
         {
            "Valid": not bool(issues),
            "message": (
               "Cart is valid."
               if not issues
               else "Some cart items need attention."
            ),
            "issues": issues,
         },
         status=status.HTTP_200_OK,
      )


      