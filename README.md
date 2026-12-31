
# 🛒 ShopSphere — E-commerce Backend

**ShopSphere** is a Django-based e-commerce backend application developed to demonstrate practical backend engineering skills, REST API development, database management, authentication, business logic, and deployment.

The project follows a modular Django architecture and provides essential e-commerce functionalities, including user management, product management, shopping cart, order processing, and sandbox payment integration.

## 🌐 Live Demo & Documentation

| Resource | Link |
|---|---|
| Live Application | [ShopSphere](https://shopsphere-2nfj.onrender.com/products) |
| Swagger API Documentation | [Swagger UI](https://shopsphere-2nfj.onrender.com/api/docs/) |
| ReDoc Documentation | [ReDoc](https://shopsphere-2nfj.onrender.com/api/redoc/) |
| Source Code | [GitHub Repository](https://github.com/mamun-2025/ShopSphere) |

> **Payment Note:** SSLCommerz is currently configured in Sandbox mode for payment integration and verification.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django, Django REST Framework |
| Database | PostgreSQL, Neon PostgreSQL |
| ORM | Django ORM |
| Authentication | Custom User Model, JWT, Session Authentication |
| API Documentation | Swagger UI, ReDoc, OpenAPI |
| Payment Gateway | SSLCommerz (Sandbox) |
| Media Storage | Cloudinary |
| Static Files | WhiteNoise |
| PDF Generation | WeasyPrint |
| Application Server | Gunicorn |
| Containerization | Docker |
| Deployment | Render |
| Version Control | Git, GitHub |

---

## ✨ Core Features

### 👤 Account Management
- Custom User Model
- User Registration and Login
- Profile Management
- JWT Authentication
- Session Authentication

### 📦 Product & Category Management
- Product Management
- Category Management
- Product Details
- Product Reviews and Ratings

### 🛒 Shopping Experience
- Shopping Cart
- Wishlist
- Product Quantity Management
- Checkout Processing

### 📋 Order Management
- Order Creation
- Order History
- Order Details
- Order Cancellation

### 💳 Payment Integration
- SSLCommerz Sandbox Integration
- Payment Processing
- Payment Status Management
- Payment Verification Workflow

### ⚙️ Additional Backend Features
- Inventory and Stock Management
- Coupon and Discount Management
- Shipping Management
- Tax Management
- PDF Invoice Generation
- Django Admin Management

> Feature availability and access depend on the implemented application logic and configured environment.

---

## 🔌 REST API Endpoints

The application exposes RESTful APIs for its main e-commerce modules.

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

For complete request and response details, visit the live Swagger documentation.

---

## 🏗️ Project Architecture

ShopSphere follows a modular Django application structure.

Main application modules:

- `accounts`
- `products`
- `categories`
- `carts`
- `orders`
- `payments`
- `shipping`
- `coupons`
- `inventory`
- `invoices`
- `reviews`
- `wishlist`

### Architecture Highlights

- Modular application structure
- Custom User Model
- Django ORM for database operations
- JWT-based API authentication
- Centralized REST Framework configuration
- Environment-based configuration using `python-decouple`
- Cloudinary-based media storage
- WhiteNoise for static file serving
- Gunicorn application server
- Docker configuration for containerization

---

## 📸 Project Screenshots

<!-- Add your actual ShopSphere screenshots here -->

### Product Management

![ShopSphere Products](docs/images/Product_photo.png)

### Order Management

![ShopSphere Orders](docs/images/Order_photo.png)
)

### Payment Management

![ShopSphere Payments](docs/images/Payment_photo.png)

---

## ⚙️ Installation & Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mamun-2025/ShopSphere.git
cd ShopSphere
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```bash
venv\Scripts\Activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root and configure the required environment variables.

Typical configuration includes:

- Django Secret Key
- Database Configuration
- Cloudinary Credentials
- SSLCommerz Sandbox Credentials
- Allowed Hosts and Security Settings

Use your project's actual environment variable names and never commit secrets to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

### 9. Open the Local Application

After starting the development server:

| Page | Local URL |
|---|---|
| Application | http://127.0.0.1:8000/ |
| Django Admin | http://127.0.0.1:8000/admin/ |
| Swagger UI | http://127.0.0.1:8000/api/docs/ |
| ReDoc | http://127.0.0.1:8000/api/redoc/ |

---

## 🧪 Testing & Verification

The main e-commerce workflow has undergone manual sandbox verification.

### Manually Verified Workflow

```text
Anonymous User
      |
      v
User Registration
      |
      v
User Login
      |
      v
Shopping Cart
      |
      v
Checkout
      |
      v
Order Creation
      |
      v
SSLCommerz Sandbox Payment
      |
      v
Payment Success
```

Automated testing and expanded regression coverage are ongoing development priorities.

---

## 🚀 Deployment & Infrastructure

The project is deployed on Render and uses PostgreSQL for database management.

Deployment-related technologies:

- Render
- PostgreSQL / Neon
- Gunicorn
- WhiteNoise
- Docker
- Cloudinary
- Environment-based configuration

**Live Application:**  
https://shopsphere-2nfj.onrender.com/products

---

## 🔮 Future Improvements

Planned engineering improvements include:

- Comprehensive Unit and Integration Testing
- Transaction Management and Database Concurrency Testing
- Advanced PostgreSQL and Django ORM Optimization
- API Security and Permission Testing
- Advanced Payment Verification and Reconciliation
- Redis Caching
- Celery Background Tasks
- GitHub Actions CI/CD Pipeline
- Production Monitoring and Logging
- OWASP-Based Backend Security Review
- System Design and Scalability Improvements

---

## 🎯 Project Goal

The goal of ShopSphere is to strengthen practical backend engineering skills by building a modular, maintainable, and well-documented e-commerce backend application.

**Career Focus:** Junior Backend Developer

---

## 👨‍💻 Developer

**Mamun Bepari**  
Junior Backend Developer | Python & Django

- **Portfolio:** https://zingy-sfogliatella-37532b.netlify.app/
- **GitHub:** https://github.com/mamun-2025
- **LinkedIn:** https://www.linkedin.com/in/mamun-bepari-8b367a378/
- **LeetCode:** https://leetcode.com/u/uGgw0N3xgQ/
- **Email:** beparimamun708@gmail.com

---

*Built with Python, Django, and a passion for backend engineering.*
