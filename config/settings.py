

from django.contrib.messages import constants as messages
from pathlib import Path
from decouple import config, Csv
from datetime import timedelta



# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config("SECRET_KEY")

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config(
   "DEBUG",
   default=False,
   cast=bool,
)

# Cloudinary Configuration
CLOUDINARY_STORAGE = {
    "CLOUD_NAME": config("CLOUDINARY_CLOUD_NAME"),
    "API_KEY": config("CLOUDINARY_API_KEY"),
    "API_SECRET": config("CLOUDINARY_API_SECRET"),
}

# Cloudinary SDK Configuration
import cloudinary

cloudinary.config(
    cloud_name=CLOUDINARY_STORAGE["CLOUD_NAME"],
    api_key=CLOUDINARY_STORAGE["API_KEY"],
    api_secret=CLOUDINARY_STORAGE["API_SECRET"],
    secure=True,
)

# Allowed Hosts
ALLOWED_HOSTS = config(
   "ALLOWED_HOSTS",
   default="127.0.0.1, localhost",
   cast=Csv(),
)

# CSRF Tursted Origins
CSRF_TRUSTED_ORIGINS = config(
   "CSRF_TRUSTED_ORIGINS",
   default="",
   cast=Csv(),
)

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO",
    "https",
)

# Production Security Settings
if not DEBUG:

   # HTTPS Configuration
   SECURE_SSL_REDIRECT = True

   # Secure Cookies
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True

   # HSTS Configuration
   SECURE_HSTS_SECONDS = 31536000
   SECURE_HSTS_INCLUDE_SUBDOMAINS = False
   SECURE_HSTS_PRELOAD = False

   # Additional Security
   SECURE_CONTENT_TYPE_NOSNIFF = True
   SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"



# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Thirt-Party apps
    'rest_framework',
    'django_filters',
    'rest_framework_simplejwt.token_blacklist',
    'drf_spectacular',

    # Cloudinary 
    'cloudinary_storage',
    'cloudinary',

    # Local App
    'accounts',
    'categories',
    'products',
    'reviews',
    'inventory.apps.InventoryConfig',
    'carts',
    'wishlist',
    'taxes',
    'shipping',
    'orders',
    'payments',
    'coupons',
    'invoices',

]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',

    # WhieNoise Middleware
    'whitenoise.middleware.WhiteNoiseMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    # Local PostgreSQL
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": config("DB_NAME"),
        "USER": config("DB_USER"),
        "PASSWORD": config("DB_PASSWORD"),
        "HOST": config("DB_HOST"),
        "PORT": config("DB_PORT", default="5432"),
        "OPTIONS": {
            "sslmode": config("DB_SSLMODE", default="prefer"),
        },
    },

    # Neon PostgreSQL
    "neon": {
         "ENGINE": "django.db.backends.postgresql",
         "NAME": config("NEON_DB_NAME",default=config("DB_NAME"),),
         "USER": config("NEON_DB_USER",default=config("DB_USER"),),
         "PASSWORD": config("NEON_DB_PASSWORD",default=config("DB_PASSWORD"),),
         "HOST": config("NEON_DB_HOST",default=config("DB_HOST"),),
         "PORT": config("NEON_DB_PORT",default=config("DB_PORT", default="5432"),),
         "OPTIONS": {
            "sslmode": config("NEON_DB_SSLMODE",default=config("DB_SSLMODE", default="require"),),
         },
      },

    # Existing SQLite database
    "sqlite_source": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    },
}


# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


AUTH_USER_MODEL = "accounts.User"

# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Dhaka'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

# Configure static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [
   BASE_DIR / "static",
]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
   "default": {
      "BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage",
   },
   "staticfiles": {
      "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
   },
}



# Configure media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"



# Login and Logout Redirect URLs
LOGIN_REDIRECT_URL = "accounts:profile"
LOGOUT_REDIRECT_URL = "accounts:login"
LOGIN_URL = "accounts:login"



# Email backend configuration for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'



# Bootstrap MESSAGE_TAGS Mapping
MESSAGE_TAGS = {
   messages.DEBUG: "secondary",
   messages.INFO: "info",
   messages.SUCCESS: "success",
   messages.WARNING: "warning",
   messages.ERROR: "danger",

}



# SSLCommerz configuration
SSLCOMMERZ_STORE_ID = config(
   "SSLCOMMERZ_STORE_ID"
)

SSLCOMMERZ_STORE_PASSWORD = config(
   "SSLCOMMERZ_STORE_PASSWORD"
)

SSLCOMMERZ_IS_SANDBOX = config(
   "SSLCOMMERZ_IS_SANDBOX",
   default=True,
   cast=bool,
)

SITE_URL = config(
   "SITE_URL",
   default="http://127.0.0.1:8000",
)


# DRF Configuration
REST_FRAMEWORK = {
   "DEFAULT_AUTHENTICATION_CLASSES": [
      "rest_framework_simplejwt.authentication.JWTAuthentication",
      "rest_framework.authentication.SessionAuthentication",
   ],

   "DEFAULT_RENDERER_CLASSES": [
      'rest_framework.renderers.JSONRenderer',
      'rest_framework.renderers.BrowsableAPIRenderer',
   ],

   "DEFAULT_PARSER_CLASSES": [
      'rest_framework.parsers.JSONParser',
      'rest_framework.parsers.FormParser',
      'rest_framework.parsers.MultiPartParser',
   ],

   "DEFAULT_FILTER_BACKENDS": [
      "django_filters.rest_framework.DjangoFilterBackend",
      "rest_framework.filters.SearchFilter",
      "rest_framework.filters.OrderingFilter",
   ],

   "DEFAULT_PAGINATION_CLASS": (
      "rest_framework.pagination.PageNumberPagination"
   ),

   "PAGE_SIZE": 10,

   "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",

}

SIMPLE_JWT = {
   "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
   "REFRESH_TOKEN_LIFETIME": timedelta(days=1),

   "ROTATE_REFRESH_TOKEN": True,
   "BLACKLIST_AFTER_ROTATION": True,

   "AUTH_HEADER_TYPES": ("Bearer",),
}

SPECTACULAR_SETTINGS = {
   "TITLE": "ShopSphere API",

   "DESCRIPTION": 
   """
   ShopSphere is a comprehensive E-commerce REST API
   built with Python, Django, and Django REST Framework.

   The API provides endpoints for managing users, products,
   shopping carts, orders, payments, inventory, shipping,
   and other e-commerce operations.

   Features:
   - User Registration, Authentication and JWT Authorization
   - User Profile Management
   - Product and Category Management
   - Product Search, Filtering, Ordering, and Pagination
   - Product Reviews and Ratings
   - Shopping Cart Management
   - Wishlist Management
   - Inventory and Stock Management
   - Order creation and Management
   - Payment Integration and Transaction Management
   - Shipping Address and Shipping Method Management
   - Coupon and Discount Management
   - Tax Calculation
   - Invoice Generation
   - Role-Based Access Control
   """,

   "VERSION": "1.0.0",

   "SERVE_INCLUDE_SCHEMA": False,

   "ENUM_NAME_OVERRIDES": {
    "OrderStatusEnum": "orders.models.Order.Status",
    "OrderCancellationStatusEnum": "orders.models.OrderCancellation.Status",
    "PaymentStatusEnum": "payments.models.Payment.Status",
    "OrderPaymentMethodEnum": "orders.models.Order.PaymentMethod",
   },

}


# Django Production Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,

    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "ERROR",
        },
    },

    "loggers": {
        "django.request": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
        "django.security": {
            "handlers": ["console"],
            "level": "WARNING",
            "propagate": False,
        },
    },
}