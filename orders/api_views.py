
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema

from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.exceptions import (
    ValidationError as DRFValidationError,
    PermissionDenied as DRFPermissionDenied,
)

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .services import (
   create_order_from_cart, 
   request_order_cancellation, 
   update_order_status,
   approve_order_cancellation,
   reject_order_cancellation,
   directly_cancel_order,
)

from .models import Order, OrderCancellation

from .serializers import (
   OrderSerializer,
   CustomerOrderDetailSerializer,
   CheckoutSerializer,
   CustomerCancellationRequestSerializer,
   CancellationReviewSerializer,
   AdminDirectCancellationSerializer,
   OrderCancellationSerializer,
   AdminOrderSerializer,
   AdminOrderStatusSerializer,
   AdminOrderCancellationSerializer,
)


# Customer Order List API 
class CustomerOrderListAPIView(generics.ListAPIView):
   serializer_class = OrderSerializer
   permission_classes = [IsAuthenticated]

   def get_queryset(self):

      if getattr(self, "swagger_fake_view", False):
        return Order.objects.none()
      
      return (
         Order.objects
         .filter(user=self.request.user)
         .prefetch_related("items")
         .order_by("-created_at")
      )


# Customer Order Detail API 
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



# Customer Checkout API
class CheckoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=["Orders"],
        summary="Checkout cart",
        description="Create an order from the authenticated user's cart.",
        request=CheckoutSerializer,
        responses={
            201: OrderSerializer,
        },
    )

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


# Customer Order Cancellation API 
class CustomerOrderCancellationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=["Orders"],
        summary="Request order cancellation",
        description="Submit a cancellation request for an order.",
        request=CustomerCancellationRequestSerializer,
        responses={
            201: OrderCancellationSerializer,
        },
    )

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


# Customer Cancellation Detail API
class CustomerCancellationDetailAPIView(generics.ListAPIView):

    serializer_class = OrderCancellationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        if getattr(self, "swagger_fake_view", False):
            return OrderCancellation.objects.none()
        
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


# Admin Order List API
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
    


# Admin Order Detail API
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


# Admin Order Status Update API 
class AdminOrderStatusUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    @extend_schema(
        tags=["Orders"],
        summary="Update order status",
        description="Update the status of an order as an administrator.",
        request=AdminOrderStatusSerializer,
        responses={
            200: AdminOrderSerializer,
        },
    )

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


# Admin Cancellation List API 
class AdminCancellationListAPIView(generics.ListAPIView):
    serializer_class = AdminOrderCancellationSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_queryset(self):

        if getattr(self, "swagger_fake_view", False):
            return OrderCancellation.objects.none()
        
        if not self.request.user.has_perm(
            "orders.review_order_cancellation"
        ):
            raise DRFPermissionDenied(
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


# Admin Cancellation Approve API
class AdminCancellationApproveAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    @extend_schema(
        tags=["Orders"],
        summary="Approve cancellation request",
        description="Approve a customer's order cancellation request.",
        request=CancellationReviewSerializer,
        responses={
            200: AdminOrderCancellationSerializer,
        }
    )

    def post(self, request, cancellation_id):
        serializer = CancellationReviewSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        validated_data = serializer.validated_data

        try:
            cancellation = approve_order_cancellation(
                cancellation_id=cancellation_id,
                user=request.user,
                admin_note=validated_data.get("admin_note") or "",
                customer_message=validated_data["customer_message"],
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = AdminOrderCancellationSerializer(
            cancellation
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK,
        )


# Admin Cancellation Reject API
class AdminCancellationRejectAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    @extend_schema(
        tags=["Orders"],
        summary="Reject cancellation request",
        description="Reject a customer's order cancellation request.",
        request=CancellationReviewSerializer,
        responses={
            200: AdminOrderCancellationSerializer,
        },
    )

    def post(self, request, cancellation_id):
        serializer = CancellationReviewSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        validated_data = serializer.validated_data

        try:
            cancellation = reject_order_cancellation(
                cancellation_id=cancellation_id,
                user=request.user,
                admin_note=validated_data.get("admin_note") or "",
                customer_message=validated_data["customer_message"],
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = AdminOrderCancellationSerializer(
            cancellation
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK,
        )



# Admin Direct Cancellation API
class AdminDirectCancellationAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    @extend_schema(
        tags=["Orders"],
        summary="Directly cancel an order",
        description="Allow an administrator to directly cancel an order.",
        request=AdminDirectCancellationSerializer,
        responses={
            200: AdminOrderCancellationSerializer,
        },
    )

    def post(self, request, order_number):
        serializer = AdminDirectCancellationSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        validated_data = serializer.validated_data

        try:
            cancellation = directly_cancel_order(
                order_number=order_number,
                user=request.user,
                reason=validated_data["reason"],
                admin_note=validated_data.get("admin_note") or "",
            )

        except DjangoValidationError as exc:
            raise DRFValidationError({
                "detail": exc.messages
            })

        response_serializer = AdminOrderCancellationSerializer(
            cancellation
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK,
        )