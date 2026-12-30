

from django.http import JsonResponse
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from drf_spectacular.views import (
   SpectacularAPIView,
   SpectacularSwaggerView,
   SpectacularRedocView,
)

urlpatterns = [
    path(
       "healthz/",
       lambda request: JsonResponse({"status": "ok"}),
       name="health-check",
    ),

    path('admin/', admin.site.urls),

    # Application URLs 
    path('accounts/', include('accounts.urls')),
    path('categories/', include('categories.urls')),
    path('products/', include('products.urls')),
    path('reviews/', include('reviews.urls')),
    path('inventory/', include('inventory.urls')),
    path('cart/', include('carts.urls')),
    path("wishlist/", include("wishlist.urls")),
    path("shipping/", include("shipping.urls")),
    path("orders/", include("orders.urls")),
    path("payments/", include("payments.urls")),
    path("coupons/", include("coupons.urls")),
    path("invoices/", include("invoices.urls")),

    # DRF API URLS  
    path("api/products/", include("products.api_urls")),
    path("api/accounts/", include("accounts.api_urls")),
    path("api/categories/", include("categories.api_urls")),
    path("api/cart/", include("carts.api_urls")),
    path("api/orders/", include("orders.api_urls")),
    path("api/payments/", include("payments.api_urls")),

    # Swagger/OpenAPI Documentation
    path(
       "api/schema/",
       SpectacularAPIView.as_view(),
       name="schema",
    ),
    path(
       "api/docs/",
       SpectacularSwaggerView.as_view(),
       name="swagger-ui",
    ),
    path(
       "api/redoc/",
       SpectacularRedocView.as_view(),
       name="redoc",
    ),
    
]
if settings.DEBUG:
   urlpatterns += static(
      settings.MEDIA_URL, 
      document_root=settings.MEDIA_ROOT
    )



   
