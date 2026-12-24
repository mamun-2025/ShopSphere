
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.exceptions import (
    ValidationError as DRFValidationError,
    PermissionDenied as DRFPermissionDenied,
)

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .services import create_order_from_cart, request_order_cancellation, update_order_status
from .models import Order, OrderCancellation
from .serializers import (
   OrderSerializer,
   CustomerOrderDetailSerializer,
   OrderItemSerializer,
   CheckoutSerializer,
   CustomerCancellationRequestSerializer,
   CancellationReviewSerializer,
   AdminDirectCancellationSerializer,
   OrderCancellationSerializer,
   AdminOrderSerializer,
   AdminOrderStatusSerializer,
   AdminOrderCancellationSerializer,
)


class CustomerOrderListAPIView(generics.ListAPIView):
   serializer_class = OrderSerializer
   permission_classes = [IsAuthenticated]

   def get_queryset(self):
      return (
         Order.objects
         .filter(user=self.request.user)
         .prefetch_related("items")
         .order_by("-created_at")
      )


class CustomerOrderDetailAPIView(generics.RetrieveAPIView):
   serializer_class = CustomerOrderDetailSerializer
   permission_classes = [IsAuthenticated]

   lookup_field = "order_number"
   lookup_url_kwarg = "order_number"

   def get_queryset(self):
      return (
         Order.objects
         .filter(user=self.request.user)
         .prefetch_related(
            "items",
            "cancellations",
        )
      )



class CheckoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        validated_data = serializer.validated_data

        try:
            order = create_order_from_cart(
                user=request.user,
                shipping_address_id=validated_data["shipping_address_id"],
                shipping_method_id=validated_data["shipping_method_id"],
                payment_method=validated_data["payment_method"],
                coupon_code=validated_data.get("coupon_code"),
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = OrderSerializer(order)

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED,
        )


class CustomerOrderCancellationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_number):
        serializer = CustomerCancellationRequestSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        try:
            cancellation = request_order_cancellation(
                user=request.user,
                order_number=order_number,
                reason=serializer.validated_data["reason"],
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = OrderCancellationSerializer(
            cancellation
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED,
        )


class CustomerCancellationDetailAPIView(generics.ListAPIView):

    serializer_class = OrderCancellationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            OrderCancellation.objects
            .filter(
                order__order_number=self.kwargs["order_number"],
                order__user=self.request.user,
            )
            .select_related(
                "order",
                "initiated_by",
                "reviewed_by",
            )
            .order_by("-created_at")
            
        )


class AdminOrderListAPIView(generics.ListAPIView):
    serializer_class = AdminOrderSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_queryset(self):
        return (
            Order.objects
            .select_related("user")
            .prefetch_related(
                "items",
                "cancellations",
            )
            .order_by("-created_at")
        )
    

class AdminOrderDetailAPIView(generics.RetrieveAPIView):
    serializer_class = AdminOrderSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    lookup_field = "order_number"
    lookup_url_kwarg = "order_number"

    def get_queryset(self):
        return (
            Order.objects
            .select_related("user")
            .prefetch_related(
                "items",
                "cancellations",
            )
        )


class AdminOrderStatusUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def patch(self, request, order_number):
        serializer = AdminOrderStatusSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        new_status = serializer.validated_data["status"]

        try:
            order = update_order_status(
                order_number=order_number,
                new_status=new_status,
                user=request.user,
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = AdminOrderSerializer(order)

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK,
        )


class AdminCancellationListAPIView(generics.ListAPIView):
    serializer_class = AdminOrderCancellationSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_queryset(self):
        if not self.request.user.has_perm(
            "orders.review_order_cancellation"
        ):
            raise DRFValidationError(
                "You do not have permission to review cancellation requests."
            )

        return (
            OrderCancellation.objects
            .select_related(
                "order",
                "order__user",
                "initiated_by",
                "reviewed_by",
            )
            .order_by("-created_at")
        )