

from django.urls import path

from .api_views import (
    # Customer
    CustomerOrderListAPIView,
    CustomerOrderDetailAPIView,
    CheckoutAPIView,
    CustomerOrderCancellationAPIView,
    CustomerCancellationDetailAPIView,

    # Admin
    AdminOrderListAPIView,
    AdminOrderDetailAPIView,
    AdminOrderStatusUpdateAPIView,
    AdminCancellationListAPIView,
    AdminCancellationApproveAPIView,
    AdminCancellationRejectAPIView,
    AdminDirectCancellationAPIView,
)

app_name = "orders_api"


urlpatterns = [
    # =========================
    # Customer APIs
    # =========================

    path(
        "",
        CustomerOrderListAPIView.as_view(),
        name="customer-order-list-api",
    ),

    path(
        "checkout/",
        CheckoutAPIView.as_view(),
        name="checkout",
    ),

    path(
        "<uuid:order_number>/cancel/",
        CustomerOrderCancellationAPIView.as_view(),
        name="customer-order-cancellation",
    ),

    path(
        "<uuid:order_number>/cancellation/",
        CustomerCancellationDetailAPIView.as_view(),
        name="customer-cancellation-detail",
    ),

    path(
        "<uuid:order_number>/",
        CustomerOrderDetailAPIView.as_view(),
        name="customer-order-detail-api",
    ),


    # =========================
    # Admin APIs
    # =========================

    # Cancellation review
    path(
        "admin/cancellations/",
        AdminCancellationListAPIView.as_view(),
        name="admin-cancellation-list",
    ),

    path(
        "admin/cancellations/<int:cancellation_id>/approve/",
        AdminCancellationApproveAPIView.as_view(),
        name="admin-cancellation-approve",
    ),

    path(
        "admin/cancellations/<int:cancellation_id>/reject/",
        AdminCancellationRejectAPIView.as_view(),
        name="admin-cancellation-reject",
    ),

    # Order actions
    path(
        "admin/<uuid:order_number>/status/",
        AdminOrderStatusUpdateAPIView.as_view(),
        name="admin-order-status-update",
    ),

    path(
        "admin/<uuid:order_number>/cancel/",
        AdminDirectCancellationAPIView.as_view(),
        name="admin-direct-order-cancellation",
    ),

    # Admin order list and detail
    path(
        "admin/",
        AdminOrderListAPIView.as_view(),
        name="admin-order-list",
    ),

    path(
        "admin/<uuid:order_number>/",
        AdminOrderDetailAPIView.as_view(),
        name="admin-order-detail",
    ),
]



"""
Part 01 — Customer Order APIs
01	Customer Order List	GET	/api/orders/
02	Checkout	POST	/api/orders/checkout/
03	Order Detail	GET	/api/orders/{order_number}/
04	Cancellation Request	POST	/api/orders/{order_number}/cancel/
05	Cancellation History	GET	/api/orders/{order_number}/cancellation/

Part 02 — Admin Order APIs
06	Admin Order List	GET	/api/orders/admin/
07	Admin Order Detail	GET	/api/orders/admin/{order_number}/
08	Update Order Status	PATCH	/api/orders/admin/{order_number}/status/
09	Cancellation Request List	GET	/api/orders/admin/cancellations/
10	Approve Cancellation	POST	/api/orders/admin/cancellations/{id}/approve/
11	Reject Cancellation	POST	/api/orders/admin/cancellations/{id}/reject/
12	Direct Admin Cancellation	POST	/api/orders/admin/{order_number}/cancel/

"""