

# 🛒 ShopSphere — E-commerce Backend

**ShopSphere** is a Django-based e-commerce backend project designed to provide essential online shopping functionalities through a structured web application and RESTful APIs.

The project focuses on practical backend development, business logic, authentication, database management, payment integration, and production-oriented deployment.

## 🚀 Technology Stack

- **Language:** Python
- **Backend:** Django, Django REST Framework
- **Database:** PostgreSQL, Neon PostgreSQL
- **Authentication:** Custom User Model, JWT, Session Authentication
- **Payment Gateway:** SSLCommerz (Sandbox)
- **API Documentation:** Swagger UI, ReDoc, OpenAPI
- **Media Storage:** Cloudinary
- **Static Files:** WhiteNoise
- **PDF Generation:** WeasyPrint
- **Server:** Gunicorn
- **Deployment:** Docker, Render
- **Version Control:** Git, GitHub

## ✨ Core Features

- Custom User Registration, Login and Profile Management
- Role-Based Access Control (RBAC)
- Product and Category Management
- Product Reviews and Ratings
- Inventory and Stock Management
- Shopping Cart and Wishlist
- Tax and Shipping Management
- Checkout and Order Processing
- Order History and Cancellation
- Coupon and Discount Management
- SSLCommerz Sandbox Payment Integration
- Payment Verification and IPN Handling
- PDF Invoice Generation
- Django Admin Management

## 🔌 REST API

The project provides RESTful APIs for the main e-commerce operations.

| Module | API Endpoint |
|---|---|
| Accounts | `/api/accounts/` |
| Categories | `/api/categories/` |
| Products | `/api/products/` |
| Cart | `/api/cart/` |
| Orders | `/api/orders/` |
| Payments | `/api/payments/` |

### API Documentation

- **Swagger UI:** `/api/docs/`
- **ReDoc:** `/api/redoc/`
- **OpenAPI Schema:** `/api/schema/`

## 🏗️ Architecture & Configuration

- Modular Django application structure.
- Custom User Model for account management.
- PostgreSQL database configuration.
- JWT-based API authentication.
- Centralized REST Framework configuration.
- Environment-based configuration using `python-decouple`.
- Cloudinary-based media storage configuration.
- WhiteNoise for static file serving.
- Production-oriented HTTPS and secure cookie settings.

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ShopSphere
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file and configure the required database, Django, Cloudinary and SSLCommerz credentials.

Never commit `.env` or secret credentials to GitHub.

**5. Run migrations**

```bash
python manage.py migrate
```

**6. Create an admin user**

```bash
python manage.py createsuperuser
```

**7. Start the development server**

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/admin/
http://127.0.0.1:8000/api/docs/
```

## 🧪 Testing & Verification

The e-commerce workflow has undergone manual sandbox verification:

```text
Anonymous User
      ↓
User Registration
      ↓
Login
      ↓
Shopping Cart
      ↓
Checkout
      ↓
Order Creation
      ↓
SSLCommerz Sandbox Payment
      ↓
Payment Success
```

Automated testing and expanded regression coverage are part of the ongoing development roadmap.

## 🔮 Future Development

The following engineering improvements are planned:

- Transaction Management and Service Layer Architecture
- Advanced PostgreSQL and ORM Optimization
- Comprehensive DRF API and JWT Security
- Unit, Integration and End-to-End Testing
- Redis Caching and Celery Background Tasks
- Advanced Payment, Refund and Reconciliation
- GitHub Actions CI/CD Pipeline
- Production Monitoring and Logging
- OWASP-Based Backend Security Audit
- System Design and Scalability Improvements
- Advanced Python and Code Refactoring

## 🎯 Project Goal

To develop ShopSphere into a secure, maintainable, well-tested and production-oriented e-commerce backend while strengthening practical backend engineering skills.

**Career Focus:** Junior Backend Developer