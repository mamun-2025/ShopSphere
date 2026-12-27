

from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import serializers, status
from drf_spectacular.utils import (
   extend_schema,
   inline_serializer,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from products.models import Product
from .models import Cart, CartItem
from .serializers import (
   CartSerializer, 
   AddCartItemSerializer, 
   UpdateCartItemSerializer,
)

from .permissions import IsCartOwner


class CartDetailView(APIView):

   permission_classes = [IsAuthenticated]

   @extend_schema(
      tags=["Carts"],
      summary="Retrieve user's cart",
      description="Retrieve the authenticated user's cart with all cart items.",
      responses={
         200: CartSerializer,
      },
   )

   def get(self, request):
      cart, _ = Cart.objects.get_or_create(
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

   @extend_schema(
      tags=["Carts"],
      summary="Add product to cart",
      description="Add a product to the authenticated user's cart.",
      request=AddCartItemSerializer,
      responses={
         200: CartSerializer,
         201: CartSerializer,
      },
   )

   def post(self, request):

      serializer = AddCartItemSerializer(
         data=request.data
      )
      serializer.is_valid(raise_exception=True)

      product_id = serializer.validated_data["product_id"]
      quantity = serializer.validated_data["quantity"]

      with transaction.atomic():

          # 1. Get and Lock Cart
         cart, _ = Cart.objects.get_or_create(
            user=request.user,
         )

         # 2. Lock Cart
         cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=cart.pk,
            user=request.user,
         )

         # 3. Lock Product
         product = get_object_or_404(
            Product.objects.select_for_update(),
            pk=product_id,
         )

         # 4. Lock existing CartItem
         cart_item = (
            CartItem.objects
            .select_for_update()
            .filter(
               cart=cart, 
               product=product
            )
            .first()
         )


         if not product.is_active:
            raise ValidationError({
               "product": "This product is currently unavailable."
            })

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

         # 5. Create or update CartItem
         if cart_item:
            cart_item.quantity = new_quantity
            cart_item.save(update_fields=["quantity"])
            response_status = status.HTTP_200_OK

         else:
            CartItem.objects.create(
               cart=cart,
               product=product,
               quantity=new_quantity,
            )
            response_status = status.HTTP_201_CREATED

         cart_id = cart.pk

      # 6. Fetch Update Cart
      cart = (
         Cart.objects
         .prefetch_related('items__product')
         .get(pk=cart.pk)
      )

      return Response(
         CartSerializer(cart).data,
         status=response_status,
      )


class CartItemUpdateView(APIView):
   
   permission_classes = [IsAuthenticated, IsCartOwner]

   @extend_schema(
      tags=["Carts"],
      summary="Update cart item quantity",
      description="Update the quantity of an existing cart item.",
      request=UpdateCartItemSerializer,
      responses={
         200: CartSerializer,
      },
   )

   def patch(self, request, pk):

      serializer = UpdateCartItemSerializer(data=request.data)
      serializer.is_valid(raise_exception=True)

      quantity = serializer.validated_data["quantity"]

      # Read cart_id only.
      # This query does not acquire a row lock.
      initial_item = get_object_or_404(
         CartItem.objects.only(
               "id",
               "cart_id",
         ),
         pk=pk,
         cart__user=request.user,
      )

      with transaction.atomic():

         # 1. Lock Cart
         cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=initial_item.cart_id,
            user=request.user,
         )

         # 2. Lock Product
         product = get_object_or_404(
            Product.objects.select_for_update(),
            pk=(
               CartItem.objects
               .only("product_id")
               .get(pk=pk, cart=cart)
               .product_id
            ),
         )

         # 3. Lock CartItem
         cart_item = get_object_or_404(
            CartItem.objects.select_for_update(),
            pk=pk,
            cart=cart,
         )

         self.check_object_permissions(request, cart_item)

         if not product.is_active:
               raise ValidationError({
                  "product": "This product is unavailable."
               })

         if quantity > product.stock:
               raise ValidationError({
                  "quantity": (
                     f"Only {product.stock} item(s) "
                     "are currently available."
                  )
               })

         cart_item.quantity = quantity
         cart_item.save(update_fields=["quantity"])

         cart_id = cart.pk

      # 4. Fetch updated Cart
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

   @extend_schema(
      tags=["Carts"],
      summary="Remove cart item",
      description="Remove an item from the authenticated user's cart.",
      responses={
         200: CartSerializer,
      },
   )

   def delete(self, request, pk):

      Initial_item = get_object_or_404(
         CartItem.objects.only(
            "id",
            "cart_id",
         ),
         pk=pk,
         cart__user=request.user,
      )

      with transaction.atomic():

         # 1. Lock Cart
         cart = get_object_or_404(
            Cart.objects.select_for_update(),
            pk=Initial_item.cart_id,
            user=request.user,
         )

         # 2. Lock CartItem
         cart_item = get_object_or_404(
            CartItem.objects
            .select_for_update(),
            pk=pk,
            cart=cart,
         )

         self.check_object_permissions(
            request, 
            cart_item
         )

         cart_id = cart.pk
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

   @extend_schema(
      tags=["Carts"],
      summary="Validate cart",
      description="Check whether cart items have sufficient stock.",
      responses={
         200: inline_serializer(
            name="CartValidationResponseSerializer",
            fields={
               "valid": serializers.BooleanField(),
               "message": serializers.CharField(),
               "issues": serializers.ListField(
                  child=serializers.JSONField(),
               ),
            },
         ),
      },
   )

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


      