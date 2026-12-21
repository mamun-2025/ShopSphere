

# 🚀 ShopSphere --- Development Roadmap
- Project: ShopSphere --- Django E-commerce Backend
- Purpose: Build a practical, production-oriented e-commerce backend
while developing strong backend engineering, database, API, testing,
and deployment skills.
- Roadmap status: M1--M6 completed; M7 in progress; M8 onward
planned/in progress as described below.

---

# 🎯 1. Project Overview
ShopSphere is a Django-based e-commerce application. The project is
being developed incrementally, starting with core e-commerce
functionality and progressing toward a robust backend architecture with
APIs, authentication, testing, delivery management, background
processing, real-time updates, and production deployment.

The roadmap separates implemented functionality from future
engineering goals. A feature should be marked complete only after
implementation and testing.
Learning and development workflow
For each major topic, follow this cycle:
1. Learn the concept and terminology.
2. Understand why it is needed and how it works.
3. Implement it in a small, controlled example.
4. Integrate it into ShopSphere where appropriate.
5. Experiment with edge cases and failure scenarios.
6. Test expected and unexpected behavior.
7. Document the implementation and decisions.
8. Commit stable changes to Git.

---

# 🛠️ 2. Technology Stack

```text
   Category                      Technology
   ____________________          _______________________________________
1. Programming Language          ➡️ Python
2. Backend Framework             ➡️ Django
3. Database ORM                  ➡️ Django ORM
4. Database                      ➡️ PostgreSQL
5. API Development               ➡️ Django REST Framework (DRF)
6. Authentication                ➡️ Custom User Model, RBAC, JWT
7. Payment Gateway               ➡️ SSLCommerz Sandbox
8. Frontend                      ➡️ HTML, CSS, JavaScript, Bootstrap
9. File Handling                 ➡️ Pillow, Django FileField, ImageField
10. Background Tasks             ➡️ Celery
11. Message Broker/Cache         ➡️ Redis
12. Real-Time Communication      ➡️ Django Channels, WebSocket, ASGI
13. GPS & Location               ➡️ Browser Geolocation API
14. Map Integration              ➡️ Map API
15. Web Server                   ➡️ Gunicorn, Uvicorn, Nginx
16. Containerization             ➡️ Docker, Docker Compose
17. Operating System             ➡️ Linux
18. Version Control              ➡️ Git, GitHub

```
---

# 📌 3. Project Status

| Milestone    | Status |
| ------------ | ------ |
| Milestone 1  | ✅ Completed|
| Milestone 2  | ✅ Completed|
| Milestone 3  | ✅ Completed|
| Milestone 4  | ✅ Completed|
| Milestone 5  | ✅ Completed|
| Milestone 6  | ✅ Completed|
| Milestone 7  | 🟨 In Progress|
| Milestone 8  | ⬜ Not Started|
| Milestone 9  | ⬜ Not Started|
| Milestone 10 | ⬜ Not Started|
| Milestone 11 | ⬜ Not Started|
| Milestone 12 | ⬜ Not Started|
| Milestone 13 | ⬜ Not Started|
| Milestone 14 | ⬜ Not Started|

Legend:

* ⬜ Not Started
* 🟨 In Progress
* ✅ Completed

---

# 🛣️ 4. Detailed Development Roadmap

## 🟢 Milestone 01 — Project Foundation & Authentication

**Status:** ✅ Completed

### Topics

* [✅] Project Setup
* [✅] Custom User Model
* [✅] Register
* [✅] Login
* [✅] Logout
* [✅] User Profile
* [✅] Edit Profile
* [✅] Password Change
* [✅] Password Reset
* [✅] Bootstrap Layout

### Output

* [✅] Professional Authentication System

---

## 🟢 Milestone 2 — Milestone 02 — Categories & Product Management (CBV)

**Status:** ✅ Completed

### Topics

* [✅] Class-Based Views (CBV)
* [✅] ListView
* [✅] CreateView
* [✅] UpdateView
* [✅] DeleteView
* [✅] Categorie Model
* [✅] Categorie Management
* [✅] Product Model
* [✅] Product ListView
* [✅] Product DetailView
* [✅] Product CreateView
* [✅] Product UpdateView
* [✅] Product DeleteView
* [✅] Slug Management
* [✅] Product Search
* [✅] Pagination

### Output

* [✅] Professional Category & Product Management System

---

## 🟢 Milestone 3 — File Handling & Media Management

**Status:** ✅ Completed

### Topics

* [✅] MEDIA_ROOT
* [✅] MEDIA_URL
* [✅] Pillow Insatallation
* [✅] ImageField
* [✅] Product Image Upload
* [✅] Multiple Image Upload 
* [✅] FileField
* [✅] PDF Upload
* [✅] PDF Extension Validation
* [✅] File Size Validator
* [✅] Main Image Deletion
* [✅] Main Image Replacement
* [✅] PDF Image Deletion
* [✅] PDF Image Replacement
* [✅] Gallery Image Deletion
* [✅] Gallery Image Replacement
* [✅] Product Delete → All Gallery Files Cleanup

### Output

* [✅] Complete Product File & Media Management System

---

## 🟢 Milestone 4 — Product Reviews & Moderation

**Status:** ✅ Completed

### Topics

* [✅] Review App Setup
* [✅] Review Model
* [✅] Rating System
* [✅] Review Form
* [✅] Create Review
* [✅] Duplicate Review Protection
* [✅] Display Reviews
* [✅] Average Rating Calculation
* [✅] Rating Distribution
* [✅] Dynamic Star Ratings
* [✅] Database Annotation
* [✅] Update Review
* [✅] Delete Review
* [✅] Review Moderation


### Output

* [✅] Product Review & Rating System

---

## 🟢 Milestone 5 — Authorization [Role-Based Access Control (RBAC)]

**Status:** ✅ Completed

### Topics

* [✅] Django Permissions
* [✅] Django Groups
* [✅] Role Management
* [✅] Customer Authorization
* [✅] Staff Authorization 
* [✅] Manager Authorization 
* [✅] Admin Authorization 
* [✅] Object-Level Authorization
* [✅] CBV Authorization
* [✅] Function-Based Authorization
* [✅] Template Authorization  
* [✅] Django Admin Security   
* [✅] Full Authorization Testing    


### Output

* [✅] Role-Based Access Control (RBAC)
* [✅] Permission-Based Authorization
* [✅] Object-Level Authorization
* [✅] CBV/FBV Authorization
* [✅] Permission-Aware User Interface
* [✅] Authorization Test Coverage

---

## 🟢 Milestone 6 — Inventory Management

**Status:** ✅ Completed

### Topics 

* [✅] Inventory Model
* [✅] SKU Management
* [✅] Low Stock Management
* [✅] Out of Stock Management
* [✅] Stock Increase
* [✅] Stock Decrease
* [✅] Stock Validation
* [✅] Inventory Admin
* [✅] Inventory Views
* [✅] Inventory User Interface


### Output

* [✅] Inventory Management System

---

## 🟢 Milestone 7 — Business Logic

**Status:** 🟨 In Progress

### Topics

1. Shopping Cart & Wishlist

* [✅] Shopping Cart
* [✅] Add to Cart
* [✅] Update Cart Quantity
* [✅] Remove Cart Item
* [✅] Wishlist
* [✅] Add to Wishlist
* [✅] Remove from Wishlist

2. Tax & Shipping Management

* [✅] Tax Management
* [✅] Tax Calculation
* [✅] Shipping Management
* [✅] Shipping Zones
* [✅] Shipping Methods
* [✅] Shipping Fee Calculation
* [✅] Shipping Address Management

3. Checkout & Order Processing

* [✅] Checkout System
* [✅] Buy Now Functionality
* [✅] Cart Checkout
* [✅] Core Order Management
* [✅] Order Creation
* [✅] Order History
* [✅] Order Details
* [✅] Customer Order Cancellation Testing
* [✅] Order Status Transition Validation

4. Payment System

* [✅] Payment App Setup
* [✅] Payment Model
* [✅] Payment Methods
* [✅] Payment Status Management
* [✅] Multiple Payment Attempts
* [✅] Payment Processing — Payment Service ও Lifecycle
* [✅] SSLCommerz Sandbox Integration
* [✅] Server-Side Payment Verification
* [✅] Payment Callback / IPN
* [✅] Duplicate Payment Prevention (Idempotency)
* [✅] Payment Failure Handling
* [ ] Refund Management Foundation

5. Admin Order Management

* [✅] Order Management Dashboard
* [✅] Admin Order Status Management
* [✅] Order Status Transition Rules
* [✅] Order Processing Workflow
* [✅] Order Cancellation Management
* [✅] Stock Restoration on Cancellation

6. Coupon & Discount Management

* [✅] Coupon Model
* [✅] Percentage Discount
* [✅] Fixed Amount Discount
* [✅] Coupon Validation
* [✅] Expiration Date
* [✅] Minimum Order Amount
* [✅] Coupon Usage Limits
* [✅] Discount Calculation

7. Invoice Generation

* [✅] Invoice Model / Numbering
* [✅] PDF Invoice Generation
* [✅] Invoice Download
* [✅] Invoice Access Control

## Output

* [✅] Complete E-commerce Business Logic
* [✅] Payment Processing System
* [✅] Complete Order Management System
* [✅] PDF Invoice Generation


---

🟢 Milestone 08 — Signals, Database Transactions & Service Layer Architecture
Priority 1
Main Goal: Django application-এর business logic কীভাবে maintainable, reusable এবং transaction-safe রাখা যায়, সেটা শেখা।

আপনার Signals ও Transactions-এর বেশিরভাগ fundamental topic আগেই শেখা হয়েছে। এখন Service Layer Architecture এবং ShopSphere workflow audit-এ বেশি গুরুত্ব দেবেন।
Module 01 — Django Signals Advanced Understanding
Theory
- [ ] Review: Django Signal Architecture
- [ ] Review: Signal Dispatcher
- [ ] Review: Sender and Receiver
- [ ] Review: Synchronous Signal Execution
- [ ] Review: Built-in Model Signals
- [ ] Signal Execution Order
- [ ] Signal Coupling
- [ ] Signal Side Effects
- [ ] Signal Reliability
- [ ] Signal vs Explicit Function Call
- [ ] Signal vs Service Layer
- [ ] Signal vs Celery Task
- [ ] When Not to Use Signals
Practical — ShopSphere
- [ ] Existing signals.py files audit
- [ ] Existing apps.py registration audit
- [ ] Duplicate signal registration পরীক্ষা
- [ ] Recursive save() সমস্যা পরীক্ষা
- [ ] Signal receiver-এর side effects পরীক্ষা
- [ ] Signal-এর জন্য automated tests লেখা
- [ ] প্রয়োজনীয় signal use case document করা
Module 02 — Database Transactions Advanced
Theory
- [ ] Review: ACID Properties
- [ ] Transaction Lifecycle
- [ ] Transaction Boundaries
- [ ] Autocommit Mode
- [ ] transaction.atomic()
- [ ] Nested Atomic Blocks
- [ ] Savepoints
- [ ] Rollback Behaviour
- [ ] Commit Behaviour
- [ ] transaction.on_commit()
- [ ] ATOMIC_REQUESTS
- [ ] Transaction Isolation
- [ ] Read Committed
- [ ] Repeatable Read
- [ ] Serializable
- [ ] Database Locking
- [ ] Row-Level Locking
- [ ] Deadlock Fundamentals
- [ ] Race Conditions
- [ ] Concurrent Requests
Practical — ShopSphere
- [ ] Order creation transaction audit
- [ ] Order creation rollback test
- [ ] Stock deduction transaction test
- [ ] Stock restoration transaction test
- [ ] Coupon usage transaction test
- [ ] Failed order creation test
- [ ] Concurrent stock update test
- [ ] select_for_update() practical
- [ ] transaction.on_commit() practical
- [ ] Payment update transaction design
- [ ] IntegrityError handling
Module 03 — Service Layer Architecture
New Core Learning
Theory
- [ ] What Is Service Layer Architecture?
- [ ] Why Service Layer Is Needed
- [ ] Fat Views vs Thin Views
- [ ] Business Logic Separation
- [ ] Separation of Concerns
- [ ] Model Responsibilities
- [ ] Serializer Responsibilities
- [ ] View Responsibilities
- [ ] Service Responsibilities
- [ ] Signal Responsibilities
- [ ] Repository Pattern Fundamentals
- [ ] Service Functions
- [ ] Service Modules
- [ ] Service-to-Service Communication
- [ ] Transaction Boundaries in Services
- [ ] Service-Level Validation
- [ ] Domain Exceptions
- [ ] Error Handling
- [ ] Service Layer Testing
- [ ] Avoiding Circular Imports
Practical — ShopSphere
- [ ] orders/services.py review
- [ ] Order creation service audit
- [ ] Order cancellation service audit
- [ ] Inventory service design
- [ ] Stock deduction function
- [ ] Stock restoration function
- [ ] Coupon service design
- [ ] Shipping calculation service audit
- [ ] Tax calculation service audit
- [ ] Payment service structure
- [ ] Views থেকে business logic separation
- [ ] Service-level exceptions implement
- [ ] Service functions-এর tests
Module 04 — Reliable E-commerce Workflows
Theory
- [ ] Order Lifecycle
- [ ] Inventory Lifecycle
- [ ] Payment Lifecycle
- [ ] Coupon Lifecycle
- [ ] Checkout Workflow
- [ ] Order Cancellation Workflow
- [ ] Payment Failure Workflow
- [ ] Duplicate Request Handling
- [ ] Idempotency Fundamentals
- [ ] Post-Commit Processing
- [ ] Background Task Integration
Practical
- [ ] Cart → Checkout → Order workflow review
- [ ] Order → Payment workflow review
- [ ] Failed Payment → Recovery workflow design
- [ ] Order Cancellation → Stock Restoration test
- [ ] Duplicate Checkout request test
- [ ] Duplicate Payment callback test
- [ ] Email notification with on_commit()
- [ ] Future Celery integration design
- [ ] Architecture decision documentation
Module 05 — Milestone 08 Testing
- [ ] Signal Receiver Tests
- [ ] Signal Registration Tests
- [ ] Transaction Commit Tests
- [ ] Rollback Tests
- [ ] on_commit() Tests
- [ ] Database Constraint Tests
- [ ] Concurrent Stock Tests
- [ ] Order Service Tests
- [ ] Cancellation Workflow Tests
- [ ] Payment Workflow Tests
Milestone 08 Final Output
- [ ] Clean Service Layer Architecture
- [ ] Transaction-Safe Order Processing
- [ ] Reliable Inventory Workflow
- [ ] Appropriate Signal Architecture
- [ ] Tested Business Logic
- [ ] Workflow Documentation

🟢 Milestone 09 — PostgreSQL, SQL & Database Engineering
Priority 2
Main Goal: Django ORM-এর পাশাপাশি SQL এবং relational database-এর ভিতরের কাজ বুঝতে পারা।

PostgreSQL installation, Django integration, migration এবং backup আপনি আগে শিখেছেন। তাই সেগুলো revision করে SQL, design, optimization ও administration-এ বেশি সময় দেবেন।
Module 01 — PostgreSQL Fundamentals Revision
- [ ] PostgreSQL Architecture
- [ ] Database Cluster
- [ ] Database
- [ ] Schema
- [ ] Table
- [ ] Row and Column
- [ ] Database Server and Client
- [ ] PostgreSQL Roles
- [ ] Users and Privileges
- [ ] psql Commands
- [ ] PostgreSQL Configuration
- [ ] Connection Management
- [ ] PostgreSQL vs SQLite
- [ ] PostgreSQL Data Types
- [ ] UUID, JSONB, ARRAY Fundamentals
- [ ] Timestamp and Timezone
Practical
- [ ] ShopSphere database inspect
- [ ] Database users and permissions review
- [ ] PostgreSQL connection verify
- [ ] Existing schema inspect
- [ ] psql দিয়ে data query
- [ ] PostgreSQL logs inspect
Module 02 — SQL Fundamentals
Theory
- [ ] SELECT
- [ ] INSERT
- [ ] UPDATE
- [ ] DELETE
- [ ] WHERE
- [ ] DISTINCT
- [ ] AND, OR, NOT
- [ ] IN, BETWEEN, LIKE
- [ ] IS NULL
- [ ] ORDER BY
- [ ] LIMIT and OFFSET
- [ ] GROUP BY
- [ ] HAVING
- [ ] COUNT
- [ ] SUM
- [ ] AVG
- [ ] MIN and MAX
- [ ] CASE WHEN
- [ ] SQL Aliases
Practical — ShopSphere SQL
- [ ] সব Active Product বের করা
- [ ] নির্দিষ্ট Category-এর Product বের করা
- [ ] Stock 10-এর কম Product বের করা
- [ ] নির্দিষ্ট Price Range-এর Product বের করা
- [ ] প্রতিটি Category-তে কত Product আছে
- [ ] প্রতিটি Customer-এর Order Count
- [ ] Total Sales Calculation
- [ ] Monthly Sales Report
- [ ] Highest Selling Product
- [ ] Pending Order Report
Module 03 — SQL JOIN & Subqueries
Theory
- [ ] Primary Key Relationship
- [ ] Foreign Key Relationship
- [ ] INNER JOIN
- [ ] LEFT JOIN
- [ ] RIGHT JOIN
- [ ] FULL OUTER JOIN
- [ ] CROSS JOIN
- [ ] Self Join
- [ ] Multiple Table JOIN
- [ ] Subqueries
- [ ] Correlated Subqueries
- [ ] EXISTS and NOT EXISTS
- [ ] Common Table Expressions (CTE)
- [ ] UNION and UNION ALL
Practical
- [ ] User এবং Order JOIN
- [ ] Order এবং OrderItem JOIN
- [ ] Product এবং Category JOIN
- [ ] Customer-wise purchase report
- [ ] Product-wise sales report
- [ ] Customers without orders
- [ ] Products never ordered
- [ ] Highest spending customers
Module 04 — Database Design & Normalization
Theory
- [ ] Database Schema Design
- [ ] Entity and Attribute
- [ ] Primary Key
- [ ] Foreign Key
- [ ] Candidate Key
- [ ] Composite Key
- [ ] Unique Constraint
- [ ] Check Constraint
- [ ] NOT NULL Constraint
- [ ] Default Constraint
- [ ] One-to-One Relationship
- [ ] One-to-Many Relationship
- [ ] Many-to-Many Relationship
- [ ] ER Diagram Fundamentals
- [ ] Functional Dependency
- [ ] First Normal Form (1NF)
- [ ] Second Normal Form (2NF)
- [ ] Third Normal Form (3NF)
- [ ] Denormalization Fundamentals
- [ ] Cascade, Protect and Set Null
Practical
- [ ] ShopSphere ER Diagram তৈরি
- [ ] User schema review
- [ ] Product schema review
- [ ] Cart schema review
- [ ] Order schema review
- [ ] Payment schema review
- [ ] Duplicate data identify
- [ ] Missing constraints identify
- [ ] Schema improvement proposals
Module 05 — Django ORM Query Engineering
Theory
- [ ] QuerySet Fundamentals
- [ ] Lazy Evaluation
- [ ] QuerySet Evaluation
- [ ] Query Chaining
- [ ] filter()
- [ ] exclude()
- [ ] get()
- [ ] select_related()
- [ ] prefetch_related()
- [ ] N+1 Query Problem
- [ ] annotate()
- [ ] aggregate()
- [ ] F() Expressions
- [ ] Q() Objects
- [ ] Subquery()
- [ ] OuterRef()
- [ ] Exists()
- [ ] only() and defer()
- [ ] values() and values_list()
- [ ] bulk_create()
- [ ] bulk_update()
- [ ] QuerySet.update()
- [ ] QuerySet.delete()
- [ ] QuerySet Caching
Practical
- [ ] Product List API optimize
- [ ] Category API optimize
- [ ] Order History API optimize
- [ ] Admin Order API optimize
- [ ] N+1 problem reproduce
- [ ] select_related() দিয়ে solve
- [ ] prefetch_related() দিয়ে solve
- [ ] annotate() দিয়ে order count
- [ ] aggregate() দিয়ে sales calculation
- [ ] Django Debug Toolbar ব্যবহার
- [ ] Query count comparison
Module 06 — Database Indexing & Performance
Theory
- [ ] What Is Database Index?
- [ ] How Index Works
- [ ] B-Tree Index
- [ ] Single-Column Index
- [ ] Composite Index
- [ ] Unique Index
- [ ] Partial Index
- [ ] Index Selectivity
- [ ] Index Scan
- [ ] Sequential Scan
- [ ] Query Execution Plan
- [ ] EXPLAIN
- [ ] EXPLAIN ANALYZE
- [ ] Index Trade-offs
- [ ] Read vs Write Performance
Practical
- [ ] Slow query identify
- [ ] Query execution plan inspect
- [ ] Product slug index review
- [ ] Order lookup index review
- [ ] Composite index experiment
- [ ] Before/After query measurement
- [ ] Unnecessary index identify
Module 07 — Database Administration
Theory
- [ ] PostgreSQL Monitoring
- [ ] Database Connections
- [ ] Connection Limits
- [ ] Connection Pooling
- [ ] VACUUM Fundamentals
- [ ] ANALYZE Fundamentals
- [ ] Database Statistics
- [ ] Database Backup Strategy
- [ ] Point-in-Time Recovery Overview
- [ ] Database Maintenance
- [ ] Database Security
Practical
- [ ] pg_dump
- [ ] pg_restore
- [ ] Plain SQL Backup
- [ ] Custom Format Backup
- [ ] Restore Verification
- [ ] Database Connection Monitoring
- [ ] Slow Query Monitoring
- [ ] Backup and Recovery Procedure Document
Milestone 09 Final Output
- [ ] PostgreSQL Database Design Documentation
- [ ] ShopSphere ER Diagram
- [ ] SQL Query Practice Repository
- [ ] Optimized Django ORM Queries
- [ ] Indexing and Performance Report
- [ ] Verified Backup and Recovery Procedure

🟢 Milestone 10 — Django REST Framework Mastery
Priority 3
Main Goal: শুধু DRF দিয়ে API তৈরি নয়; professional, reusable, secure এবং maintainable REST API design শেখা।

আপনি প্রথমে পাঁচটি app-এর Views শেষ করবেন। এরপর এই milestone-এ existing API-গুলো deep audit ও improvement করবেন।
Module 01 — HTTP & REST Architecture Revision
- [ ] REST Architectural Style
- [ ] REST Constraints
- [ ] Client–Server Architecture
- [ ] Statelessness
- [ ] Resource-Oriented Design
- [ ] HTTP Request Lifecycle
- [ ] HTTP Response Lifecycle
- [ ] HTTP Methods
- [ ] Safe Methods
- [ ] Idempotent Methods
- [ ] HTTP Status Codes
- [ ] Request Headers
- [ ] Response Headers
- [ ] Content Negotiation
- [ ] JSON
- [ ] Query Parameters
- [ ] Request Body
- [ ] API Error Design
Module 02 — Serializers & Advanced Validation
- [ ] Serializer Fundamentals
- [ ] Serializer vs ModelSerializer
- [ ] Serializer Fields
- [ ] Field Arguments
- [ ] Required and Optional Fields
- [ ] Read-Only Fields
- [ ] Write-Only Fields
- [ ] Field-Level Validation
- [ ] Object-Level Validation
- [ ] validate()
- [ ] validate_field_name()
- [ ] create()
- [ ] update()
- [ ] Nested Serializers
- [ ] Writable Nested Serializers
- [ ] Serializer Relationships
- [ ] PrimaryKeyRelatedField
- [ ] SlugRelatedField
- [ ] HyperlinkedRelatedField
- [ ] Serializer Context
- [ ] Validation Error Structure
Practical — ShopSphere
- [ ] Registration Serializer audit
- [ ] Product Serializer audit
- [ ] Category Serializer audit
- [ ] Cart Serializer audit
- [ ] Checkout Serializer audit
- [ ] Order Serializer audit
- [ ] Password validation
- [ ] Quantity validation
- [ ] Stock validation
- [ ] Nested Order Items
- [ ] Serializer error response tests
Module 03 — API Views & Routing Architecture
- [ ] Function-Based API Views
- [ ] @api_view
- [ ] APIView
- [ ] GenericAPIView
- [ ] ListModelMixin
- [ ] CreateModelMixin
- [ ] RetrieveModelMixin
- [ ] UpdateModelMixin
- [ ] DestroyModelMixin
- [ ] Generic Views
- [ ] ListAPIView
- [ ] CreateAPIView
- [ ] RetrieveAPIView
- [ ] UpdateAPIView
- [ ] DestroyAPIView
- [ ] ListCreateAPIView
- [ ] RetrieveUpdateAPIView
- [ ] RetrieveUpdateDestroyAPIView
- [ ] ViewSet
- [ ] GenericViewSet
- [ ] ModelViewSet
- [ ] ReadOnlyModelViewSet
- [ ] Custom Actions
- [ ] @action
- [ ] Routers
- [ ] DefaultRouter
- [ ] SimpleRouter
- [ ] Choosing the Right View Type
Practical
- [ ] Accounts Generic Views audit
- [ ] Products Generic Views audit
- [ ] Categories ModelViewSet audit
- [ ] Cart APIView audit
- [ ] Orders APIView and Generic Views audit
- [ ] One GenericAPIView + Mixins demonstration
- [ ] Custom Category Action
- [ ] Router URL inspection
- [ ] Compare different View types
- [ ] Document why a View type was chosen
Module 04 — Authentication & Permissions
- [ ] Authentication Fundamentals
- [ ] Session Authentication
- [ ] Basic Authentication
- [ ] Token Authentication
- [ ] Authentication Classes
- [ ] Permission Classes
- [ ] AllowAny
- [ ] IsAuthenticated
- [ ] IsAdminUser
- [ ] IsAuthenticatedOrReadOnly
- [ ] Custom Permissions
- [ ] Object-Level Permissions
- [ ] Role-Based Authorization
- [ ] Ownership Checks
- [ ] Permission Evaluation
- [ ] Throttling
- [ ] AnonRateThrottle
- [ ] UserRateThrottle
- [ ] ScopedRateThrottle
- [ ] CORS Fundamentals
- [ ] Sensitive Data Protection
Practical
- [ ] Customer-only endpoints
- [ ] Admin-only endpoints
- [ ] Product write permission
- [ ] Order ownership permission
- [ ] Cart ownership permission
- [ ] Unauthorized request test
- [ ] Permission denied test
- [ ] Throttling test
- [ ] Sensitive field exposure audit
Module 05 — API Query Features
- [ ] Filtering Fundamentals
- [ ] DjangoFilterBackend
- [ ] SearchFilter
- [ ] OrderingFilter
- [ ] Custom FilterSet
- [ ] Pagination Fundamentals
- [ ] PageNumberPagination
- [ ] LimitOffsetPagination
- [ ] CursorPagination
- [ ] Custom Pagination
- [ ] Query Parameter Validation
- [ ] Query Optimization
- [ ] API Versioning
- [ ] Versioning Strategies
Practical
- [ ] Product search
- [ ] Category filtering
- [ ] Price range filtering
- [ ] Product ordering
- [ ] Product pagination
- [ ] Order history pagination
- [ ] Invalid query parameter test
- [ ] API versioning demonstration
Module 06 — API Error Handling & Documentation
- [ ] DRF Exception Handling
- [ ] APIException
- [ ] ValidationError
- [ ] NotFound
- [ ] PermissionDenied
- [ ] AuthenticationFailed
- [ ] Custom Exception Handler
- [ ] Standardized Error Response
- [ ] OpenAPI Schema
- [ ] Swagger UI
- [ ] ReDoc
- [ ] API Documentation
- [ ] Request and Response Examples
- [ ] API Documentation Maintenance
Practical
- [ ] Common error response format
- [ ] Custom exception handler
- [ ] Swagger endpoint documentation
- [ ] Authentication documentation
- [ ] Request body examples
- [ ] Response examples
- [ ] Error response examples
- [ ] API documentation review
Module 07 — ShopSphere API Engineering
- [ ] Accounts API
- [ ] Category API
- [ ] Product List API
- [ ] Product Detail API
- [ ] Product Search API
- [ ] Product Filter API
- [ ] Review API
- [ ] Cart API
- [ ] Wishlist API
- [ ] Coupon API
- [ ] Shipping API
- [ ] Tax API
- [ ] Checkout API
- [ ] Order API
- [ ] Payment API
- [ ] Invoice API
- [ ] Admin Management API
Final Output
- [ ] Complete API architecture document
- [ ] Reusable serializers
- [ ] Secure API permissions
- [ ] Consistent error responses
- [ ] API performance report
- [ ] Complete Swagger documentation
- [ ] Postman collection
🟢 Milestone 11 — JWT Authentication & API Security
Priority 4
Main Goal: Secure authentication এবং authorization system বুঝে implement করা।
Module 01 — Authentication Fundamentals
- [ ] Authentication vs Authorization
- [ ] Session-Based Authentication
- [ ] Token-Based Authentication
- [ ] JWT Authentication
- [ ] Authentication Lifecycle
- [ ] Anonymous User
- [ ] Authenticated User
- [ ] User Identity
- [ ] Authentication Backend
Module 02 — JWT Fundamentals
- [ ] What Is JSON Web Token?
- [ ] JWT Structure
- [ ] Header
- [ ] Payload
- [ ] Signature
- [ ] Base64URL Encoding
- [ ] Signing vs Encryption
- [ ] Claims
- [ ] Registered Claims
- [ ] Custom Claims
- [ ] Access Token
- [ ] Refresh Token
- [ ] Token Verification
- [ ] Token Expiration
- [ ] JWT Authentication Flow
Module 03 — SimpleJWT Integration
- [ ] SimpleJWT Installation
- [ ] SimpleJWT Configuration
- [ ] Token Obtain Endpoint
- [ ] Token Refresh Endpoint
- [ ] Token Verify Endpoint
- [ ] Access Token Lifetime
- [ ] Refresh Token Lifetime
- [ ] Token Rotation
- [ ] Refresh Token Blacklisting
- [ ] Logout Flow
- [ ] Token Revocation
- [ ] Custom Token Claims
- [ ] Authentication Classes
Module 04 — API Protection
- [ ] Protected Endpoints
- [ ] Public Endpoints
- [ ] Authenticated User Context
- [ ] Role-Based Authorization
- [ ] Admin Permissions
- [ ] Customer Permissions
- [ ] Object-Level Permissions
- [ ] Ownership Validation
- [ ] Custom Permission Classes
- [ ] Authentication Error Handling
Module 05 — JWT Security
- [ ] Token Expiration
- [ ] Refresh Token Protection
- [ ] Token Storage Strategy
- [ ] HTTPS Requirement
- [ ] Secure Cookies
- [ ] HttpOnly Cookies
- [ ] SameSite Cookies
- [ ] XSS
- [ ] CSRF
- [ ] CORS
- [ ] Secret Key Management
- [ ] Token Revocation
- [ ] Brute-Force Protection
- [ ] Rate Limiting
- [ ] Password Security
- [ ] OWASP Authentication Risks
Module 06 — JWT Testing
- [ ] Token Obtain Tests
- [ ] Token Refresh Tests
- [ ] Token Verify Tests
- [ ] Expired Token Tests
- [ ] Invalid Token Tests
- [ ] Blacklisted Token Tests
- [ ] Logout Tests
- [ ] Protected Endpoint Tests
- [ ] Role-Based Access Tests
- [ ] Ownership Tests
- [ ] Brute-Force Protection Tests
Milestone 11 Final Output
- [ ] Secure JWT Authentication
- [ ] Protected ShopSphere APIs
- [ ] Refresh and Logout Flow
- [ ] Role-Based Authorization
- [ ] Authentication Security Tests

🟢 Milestone 12 — Linux, Networking & Web Server Fundamentals
Priority 5
Main Goal: Django application কীভাবে Linux server-এ চলে, request কীভাবে server-এ আসে এবং response কীভাবে user-এর কাছে যায়, তা বুঝতে পারা।

আপনি WSL2 Ubuntu ব্যবহার করছেন, তাই প্রথমে Ubuntu-তে practical করবেন। পরে remote Linux server-এ একই কাজ করবেন।
Module 01 — Linux Fundamentals
- [ ] Linux Architecture
- [ ] Linux Kernel
- [ ] Shell and Terminal
- [ ] Linux File System
- [ ] Root Directory
- [ ] Home Directory
- [ ] Absolute and Relative Paths
- [ ] File vs Directory
- [ ] File Operations
- [ ] Directory Operations
- [ ] Hidden Files
- [ ] File Permissions
- [ ] Read, Write, Execute
- [ ] Users and Groups
- [ ] Root User
- [ ] sudo
- [ ] Environment Variables
- [ ] PATH Variable
Module 02 — Linux Commands
- [ ] pwd
- [ ] ls
- [ ] cd
- [ ] mkdir
- [ ] touch
- [ ] cp
- [ ] mv
- [ ] rm
- [ ] cat
- [ ] less
- [ ] head
- [ ] tail
- [ ] grep
- [ ] find
- [ ] chmod
- [ ] chown
- [ ] ps
- [ ] top
- [ ] kill
- [ ] df
- [ ] du
- [ ] free
- [ ] curl
- [ ] wget
Module 03 — Process & Service Management
- [ ] Process Fundamentals
- [ ] Process ID
- [ ] Foreground vs Background
- [ ] Process Signals
- [ ] Process Monitoring
- [ ] Service Fundamentals
- [ ] systemd
- [ ] systemctl
- [ ] Journal Logs
- [ ] Cron Jobs
- [ ] Bash Scripting
- [ ] Shell Environment
Module 04 — Networking Fundamentals
- [ ] Computer Networking Introduction
- [ ] Client–Server Architecture
- [ ] IP Address
- [ ] Public vs Private IP
- [ ] IPv4 and IPv6
- [ ] DNS
- [ ] Domain Name
- [ ] Port
- [ ] TCP
- [ ] UDP
- [ ] HTTP
- [ ] HTTPS
- [ ] TLS/SSL Fundamentals
- [ ] Request and Response
- [ ] Network Socket
- [ ] Firewall
- [ ] SSH
- [ ] DNS Resolution
- [ ] Reverse Proxy
Module 05 — Web Server Architecture
- [ ] Web Server vs Application Server
- [ ] WSGI Fundamentals
- [ ] ASGI Fundamentals
- [ ] Gunicorn
- [ ] Nginx
- [ ] Reverse Proxy
- [ ] Static File Serving
- [ ] Media File Serving
- [ ] Worker Processes
- [ ] Server Logs
- [ ] Server Configuration
Module 06 — Practical Deployment Lab
- [ ] Ubuntu server setup
- [ ] SSH connection
- [ ] Linux user configuration
- [ ] Python environment setup
- [ ] Django production configuration
- [ ] Gunicorn configuration
- [ ] Nginx configuration
- [ ] Static file configuration
- [ ] HTTPS configuration
- [ ] Firewall configuration
- [ ] Server log inspection
- [ ] Failed service debugging
- [ ] Application restart and recovery
Final Output: ShopSphere-এর production server architecture নিজে explain এবং troubleshoot করতে পারবেন।
🟢 Milestone 13 — Docker & Containerization
Priority 6
Main Goal: Application, database এবং প্রয়োজনীয় services-কে reproducible container environment-এ চালানো শেখা।
Module 01 — Container Fundamentals
- [ ] What Is Virtualization?
- [ ] What Is Containerization?
- [ ] Virtual Machine vs Container
- [ ] Docker Introduction
- [ ] Docker Architecture
- [ ] Docker Engine
- [ ] Docker Client
- [ ] Docker Daemon
- [ ] Docker Registry
- [ ] Docker Hub
- [ ] Image vs Container
- [ ] Container Lifecycle
- [ ] Container Isolation
- [ ] Container Networking
Module 02 — Docker Commands
- [ ] docker version
- [ ] docker info
- [ ] docker images
- [ ] docker pull
- [ ] docker build
- [ ] docker run
- [ ] docker ps
- [ ] docker stop
- [ ] docker start
- [ ] docker restart
- [ ] docker rm
- [ ] docker rmi
- [ ] docker logs
- [ ] docker exec
- [ ] docker inspect
- [ ] docker stats
Module 03 — Dockerfile
- [ ] Dockerfile Fundamentals
- [ ] Base Image
- [ ] FROM
- [ ] WORKDIR
- [ ] COPY
- [ ] RUN
- [ ] ENV
- [ ] EXPOSE
- [ ] CMD
- [ ] ENTRYPOINT
- [ ] Build Context
- [ ] Docker Layers
- [ ] Layer Caching
- [ ] .dockerignore
- [ ] Multi-Stage Build
- [ ] Non-Root Container User
Module 04 — Docker Compose
- [ ] What Is Docker Compose?
- [ ] Compose File Structure
- [ ] Services
- [ ] Networks
- [ ] Volumes
- [ ] Environment Variables
- [ ] depends_on
- [ ] Health Checks
- [ ] Service Dependencies
- [ ] Container Communication
- [ ] Persistent Storage
- [ ] Compose Profiles
Module 05 — ShopSphere Docker Practical
- [ ] Create ShopSphere Dockerfile
- [ ] Create .dockerignore
- [ ] Configure Django container
- [ ] Configure PostgreSQL container
- [ ] Configure Docker Compose
- [ ] Configure environment variables
- [ ] Configure persistent database volume
- [ ] Configure container network
- [ ] Run migrations
- [ ] Collect static files
- [ ] Run Gunicorn
- [ ] Configure production settings
- [ ] Test API from outside container
- [ ] Inspect logs
- [ ] Debug container errors
- [ ] Restart containers
- [ ] Verify database persistence
Module 06 — Docker Security & Production
- [ ] Non-Root Containers
- [ ] Secrets Management
- [ ] Image Version Pinning
- [ ] Minimal Base Images
- [ ] Image Vulnerability Scanning
- [ ] Container Resource Limits
- [ ] Health Checks
- [ ] Production vs Development Compose
- [ ] Container Backup Strategy
Final Output:
- [ ] Production-oriented Dockerfile
- [ ] Docker Compose configuration
- [ ] Django + PostgreSQL container setup
- [ ] Persistent data configuration
- [ ] Container troubleshooting documentation
🟢 Milestone 14 — Testing, Debugging & Software Quality
Priority 7
Main Goal: নিজের code-এর correctness প্রমাণ করা, bug খুঁজে বের করা এবং production-quality software maintain করা।

এই milestone-এ বিশেষ গুরুত্ব দেবেন। কারণ শুধু feature implement করা একজন ভালো Backend Engineer হওয়ার জন্য যথেষ্ট নয়।
Module 01 — Software Testing Fundamentals
- [ ] What Is Software Testing?
- [ ] Why Testing Is Needed
- [ ] Manual vs Automated Testing
- [ ] Unit Testing
- [ ] Integration Testing
- [ ] Functional Testing
- [ ] Regression Testing
- [ ] End-to-End Testing
- [ ] Smoke Testing
- [ ] Test Case
- [ ] Test Scenario
- [ ] Test Suite
- [ ] Test Coverage
- [ ] Test Isolation
- [ ] Test Pyramid
- [ ] Positive Testing
- [ ] Negative Testing
- [ ] Edge Case Testing
- [ ] Boundary Value Testing
Module 02 — Python Testing
- [ ] Python unittest
- [ ] TestCase
- [ ] Test Methods
- [ ] Assertions
- [ ] setUp()
- [ ] tearDown()
- [ ] setUpClass()
- [ ] Mocking Fundamentals
- [ ] unittest.mock
- [ ] patch()
- [ ] MagicMock
- [ ] Exception Testing
- [ ] Test Discovery
Module 03 — Django Testing
- [ ] Django TestCase
- [ ] SimpleTestCase
- [ ] TransactionTestCase
- [ ] Test Database
- [ ] Database Fixtures
- [ ] Model Tests
- [ ] Model Validation Tests
- [ ] Manager Tests
- [ ] QuerySet Tests
- [ ] Authentication Tests
- [ ] Permission Tests
- [ ] Middleware Tests
- [ ] Signal Tests
- [ ] Transaction Tests
Module 04 — DRF API Testing
- [ ] APITestCase
- [ ] APIClient
- [ ] APIRequestFactory
- [ ] Force Authentication
- [ ] API Response Testing
- [ ] HTTP Status Testing
- [ ] JSON Response Testing
- [ ] Serializer Validation Testing
- [ ] Authentication Testing
- [ ] Permission Testing
- [ ] Ownership Testing
- [ ] Pagination Testing
- [ ] Filtering Testing
- [ ] Error Response Testing
- [ ] Throttling Testing
Module 05 — Pytest & Advanced Testing
- [ ] Pytest Fundamentals
- [ ] Test Functions
- [ ] Assertions
- [ ] Fixtures
- [ ] Fixture Scope
- [ ] Parametrization
- [ ] Markers
- [ ] pytest-django
- [ ] Factory Boy Fundamentals
- [ ] Test Data Factories
- [ ] Mocking External Services
- [ ] Coverage.py
- [ ] Test Coverage Reports
- [ ] Continuous Test Execution
Module 06 — ShopSphere Testing Architecture
Accounts
- [ ] Registration Tests
- [ ] Login Tests
- [ ] Profile Tests
- [ ] Password Change Tests
- [ ] Authentication Tests
- [ ] Permission Tests
Products & Categories
- [ ] Product CRUD Tests
- [ ] Product Search Tests
- [ ] Product Filtering Tests
- [ ] Product Pagination Tests
- [ ] Category CRUD Tests
- [ ] Admin Permission Tests
- [ ] Validation Tests
Carts
- [ ] Add Cart Item Tests
- [ ] Update Quantity Tests
- [ ] Remove Item Tests
- [ ] Clear Cart Tests
- [ ] Stock Validation Tests
- [ ] Cart Ownership Tests
- [ ] Inactive Product Tests
Orders
- [ ] Checkout Tests
- [ ] Order Creation Tests
- [ ] Order History Tests
- [ ] Order Detail Tests
- [ ] Cancellation Tests
- [ ] Status Transition Tests
- [ ] Stock Deduction Tests
- [ ] Stock Restoration Tests
- [ ] Coupon Tests
- [ ] Shipping Calculation Tests
- [ ] Tax Calculation Tests
- [ ] Transaction Rollback Tests
- [ ] Concurrent Order Tests
Payment
- [ ] Payment Creation Tests
- [ ] Payment Verification Tests
- [ ] Duplicate Callback Tests
- [ ] Failed Payment Tests
- [ ] Payment Status Tests
- [ ] Mock Gateway Tests
Module 07 — Debugging & Code Quality
Theory
- [ ] Debugging Fundamentals
- [ ] Reading Python Tracebacks
- [ ] Exception Analysis
- [ ] Breakpoints
- [ ] Logging
- [ ] Debugging Database Queries
- [ ] Debugging API Requests
- [ ] Root Cause Analysis
- [ ] Code Smells
- [ ] Refactoring
- [ ] Technical Debt
- [ ] PEP 8
- [ ] SOLID Principles
- [ ] DRY
- [ ] KISS
- [ ] Separation of Concerns
- [ ] Static Code Analysis
- [ ] Linting
- [ ] Formatting
Practical
- [ ] ShopSphere traceback analysis
- [ ] Logging configuration
- [ ] Python debugger ব্যবহার
- [ ] Ruff configuration
- [ ] Code formatting
- [ ] Duplicate code refactor
- [ ] Complex function refactor
- [ ] Test failure debugging
- [ ] Coverage report generate
- [ ] CI pipeline-এ test run
Module 08 — Testing in Production Workflow
- [ ] Development Testing
- [ ] Staging Testing
- [ ] Production Smoke Testing
- [ ] Regression Testing Before Release
- [ ] Database Migration Testing
- [ ] Deployment Verification
- [ ] Health Check Testing
- [ ] Rollback Testing
- [ ] Production Error Investigation
Milestone 14 Final Output
- [ ] ShopSphere Automated Test Suite
- [ ] Unit and Integration Tests
- [ ] API Permission and Security Tests
- [ ] Order and Transaction Tests
- [ ] Test Coverage Report
- [ ] Debugging Documentation
- [ ] CI-Compatible Test Suite


🟢 Milestone 15 — Redis, Caching & Background Task Processing
Priority 1
Main Goal: Application-এর performance উন্নত করা এবং slow operations background-এ execute করা শেখা।
Module 01 — Caching Fundamentals
- [ ] What Is Caching?
- [ ] Why Caching Is Needed
- [ ] Cache Hit and Cache Miss
- [ ] Cache Expiration
- [ ] Time to Live (TTL)
- [ ] Cache Invalidation
- [ ] Cache Eviction
- [ ] Cache Consistency
- [ ] Cache-Aside Pattern
- [ ] Write-Through Cache
- [ ] Write-Behind Cache
- [ ] Distributed Caching
- [ ] Cache Stampede
- [ ] Cache Penetration
Module 02 — Redis Fundamentals
- [ ] What Is Redis?
- [ ] Redis Architecture
- [ ] In-Memory Data Storage
- [ ] Redis vs PostgreSQL
- [ ] Redis CLI
- [ ] Redis Keys
- [ ] Strings
- [ ] Lists
- [ ] Sets
- [ ] Sorted Sets
- [ ] Hashes
- [ ] Expiration
- [ ] Persistence Fundamentals
- [ ] Redis Transactions
- [ ] Redis Pub/Sub
- [ ] Redis Security
Module 03 — Django Redis Integration
- [ ] Django Cache Framework
- [ ] Redis Cache Backend
- [ ] Cache Configuration
- [ ] Low-Level Cache API
- [ ] Per-View Cache
- [ ] Template Fragment Cache
- [ ] Cache Key Design
- [ ] Cache Invalidation Strategy
- [ ] Cache Testing
Practical — ShopSphere
- [ ] Cache Product List
- [ ] Cache Category List
- [ ] Cache Product Details
- [ ] Invalidate cache after product update
- [ ] Cache expiration experiment
- [ ] Compare cached and uncached response performance
Module 04 — Asynchronous Processing
- [ ] Synchronous vs Asynchronous
- [ ] Blocking vs Non-Blocking
- [ ] Background Task Fundamentals
- [ ] Message Queue
- [ ] Task Queue
- [ ] Producer and Consumer
- [ ] Worker Process
- [ ] Task Scheduling
- [ ] Task Retry
- [ ] Task Timeout
- [ ] Task Idempotency
Module 05 — Celery
- [ ] What Is Celery?
- [ ] Celery Architecture
- [ ] Celery Broker
- [ ] Celery Worker
- [ ] Celery Result Backend
- [ ] Celery Configuration
- [ ] Shared Task
- [ ] Task Retry
- [ ] Retry with Backoff
- [ ] Task Failure Handling
- [ ] Celery Beat
- [ ] Periodic Tasks
- [ ] Task Monitoring
Practical — ShopSphere
- [ ] Order Confirmation Email
- [ ] Invoice Generation
- [ ] Product Stock Alert
- [ ] Scheduled Reports
- [ ] Failed Task Retry
- [ ] Periodic Cleanup Tasks
- [ ] Celery + Redis Docker Integration
Final Output: Redis caching এবং Celery background task system-সহ উন্নত ShopSphere।
🟢 Milestone 16 — Payment Gateway & External API Integration
Priority 2
Main Goal: External services-এর সঙ্গে secure ও reliable communication তৈরি করা।
Module 01 — External API Fundamentals
- [ ] What Is a Third-Party API?
- [ ] API Integration Lifecycle
- [ ] HTTP Client
- [ ] Python Requests
- [ ] GET, POST, PUT, PATCH, DELETE
- [ ] Request Headers
- [ ] API Authentication
- [ ] API Keys
- [ ] Bearer Tokens
- [ ] Request Timeout
- [ ] Connection Timeout
- [ ] Retry Strategy
- [ ] Exponential Backoff
- [ ] Rate Limits
- [ ] API Error Handling
- [ ] External API Response Validation
Module 02 — Payment Fundamentals
- [ ] Payment Lifecycle
- [ ] Payment Authorization
- [ ] Payment Capture
- [ ] Payment Verification
- [ ] Payment Settlement
- [ ] Payment Failure
- [ ] Payment Refund
- [ ] Payment Status
- [ ] Payment Reference
- [ ] Transaction ID
- [ ] Payment Reconciliation
- [ ] Idempotent Payment Processing
- [ ] Duplicate Payment Prevention
Module 03 — Payment Gateway Architecture
- [ ] Payment Gateway Introduction
- [ ] Payment Initiation
- [ ] Gateway Redirect
- [ ] Success Callback
- [ ] Failure Callback
- [ ] Cancellation Callback
- [ ] Server-to-Server Validation
- [ ] Webhook Fundamentals
- [ ] Webhook Signature Verification
- [ ] Duplicate Webhook Handling
- [ ] Payment Retry
- [ ] Refund Workflow
- [ ] Gateway Error Handling
Module 04 — Practical ShopSphere Integration
- [ ] SSLCommerz Sandbox Setup
- [ ] Payment Service Architecture
- [ ] Payment Initiation Endpoint
- [ ] Payment Success Endpoint
- [ ] Payment Failure Endpoint
- [ ] Server-Side Payment Validation
- [ ] Payment Status Update
- [ ] Duplicate Callback Prevention
- [ ] Payment and Order Consistency
- [ ] Refund Workflow
- [ ] Mock Gateway Tests
- [ ] Payment Integration Documentation
Final Output: ShopSphere-এর verified payment workflow।
🟢 Milestone 17 — CI/CD, Monitoring & Production Maintenance
Priority 3
Main Goal: Code push থেকে automated testing, build এবং deployment পর্যন্ত professional workflow তৈরি করা।
Module 01 — CI/CD Fundamentals
- [ ] What Is CI?
- [ ] What Is CD?
- [ ] Continuous Integration
- [ ] Continuous Delivery
- [ ] Continuous Deployment
- [ ] Build Pipeline
- [ ] Deployment Pipeline
- [ ] Pipeline Stages
- [ ] Automated Testing
- [ ] Build Artifacts
- [ ] Deployment Strategies
- [ ] Rollback Strategy
Module 02 — GitHub Actions
- [ ] GitHub Actions Fundamentals
- [ ] Workflow
- [ ] Workflow Triggers
- [ ] Events
- [ ] Jobs
- [ ] Steps
- [ ] Actions
- [ ] Runners
- [ ] Secrets
- [ ] Environment Variables
- [ ] Workflow Dependencies
- [ ] Matrix Builds
- [ ] Artifacts
- [ ] Caching Dependencies
Module 03 — Automated ShopSphere Pipeline
- [ ] GitHub Actions Configuration
- [ ] Python Environment Setup
- [ ] Dependency Installation
- [ ] Linting
- [ ] Automated Unit Tests
- [ ] Integration Tests
- [ ] PostgreSQL Test Service
- [ ] Docker Build
- [ ] Build Verification
- [ ] Deployment Trigger
- [ ] Deployment Failure Handling
Module 04 — Logging & Monitoring
- [ ] Application Logging
- [ ] Log Levels
- [ ] DEBUG
- [ ] INFO
- [ ] WARNING
- [ ] ERROR
- [ ] CRITICAL
- [ ] Structured Logging
- [ ] Request Logging
- [ ] Error Tracking
- [ ] Performance Monitoring
- [ ] Uptime Monitoring
- [ ] Health Checks
- [ ] Database Monitoring
- [ ] Alerting Fundamentals
Module 05 — Production Maintenance
- [ ] Production Incident
- [ ] Incident Investigation
- [ ] Root Cause Analysis
- [ ] Database Backup Automation
- [ ] Restore Verification
- [ ] Deployment Rollback
- [ ] Application Recovery
- [ ] Server Resource Monitoring
- [ ] Error Log Investigation
- [ ] Maintenance Documentation
Final Output: Automated CI/CD pipeline এবং production monitoring system।
🟢 Milestone 18 — Backend Security Engineering
Priority 4
Main Goal: Application, API, user data এবং business operations নিরাপদ রাখা।
Module 01 — Web Security Fundamentals
- [ ] Security Fundamentals
- [ ] CIA Triad
- [ ] Authentication
- [ ] Authorization
- [ ] Confidentiality
- [ ] Integrity
- [ ] Availability
- [ ] Principle of Least Privilege
- [ ] Defense in Depth
- [ ] Threat Modeling
- [ ] Attack Surface
Module 02 — OWASP Web Security
- [ ] OWASP Top 10
- [ ] Broken Access Control
- [ ] Security Misconfiguration
- [ ] Cryptographic Failures
- [ ] Injection
- [ ] Authentication Failures
- [ ] Security Logging Failures
- [ ] Server-Side Request Forgery (SSRF)
- [ ] Cross-Site Scripting (XSS)
- [ ] Cross-Site Request Forgery (CSRF)
- [ ] SQL Injection
- [ ] Insecure Direct Object Reference (IDOR)
Module 03 — Django & API Security
- [ ] Django Security Settings
- [ ] CSRF Protection
- [ ] CORS Configuration
- [ ] Secure Cookies
- [ ] HTTPS
- [ ] Password Hashing
- [ ] Secret Management
- [ ] API Permissions
- [ ] Object Ownership Validation
- [ ] Input Validation
- [ ] File Upload Security
- [ ] Rate Limiting
- [ ] Brute-Force Protection
- [ ] Sensitive Data Exposure
- [ ] Secure Error Responses
Module 04 — ShopSphere Security Audit
- [ ] Accounts API Security Audit
- [ ] Product API Security Audit
- [ ] Cart Ownership Audit
- [ ] Order Ownership Audit
- [ ] Admin Permission Audit
- [ ] Payment Endpoint Audit
- [ ] File Upload Validation
- [ ] JWT Security Audit
- [ ] Environment Secrets Audit
- [ ] Security Test Cases
- [ ] Security Findings Documentation
Final Output: ShopSphere Security Audit Report এবং improved application security।
🟢 Milestone 19 — System Design & Scalable Backend Architecture
Priority 5
Main Goal: শুধু endpoint implement নয়, একটি complete backend system কীভাবে design করতে হয়, তা শেখা।
Module 01 — System Design Fundamentals
- [ ] What Is System Design?
- [ ] Functional Requirements
- [ ] Non-Functional Requirements
- [ ] Scalability
- [ ] Reliability
- [ ] Availability
- [ ] Maintainability
- [ ] Performance
- [ ] Latency
- [ ] Throughput
- [ ] Bottlenecks
- [ ] Single Point of Failure
- [ ] Capacity Planning
Module 02 — Application Architecture
- [ ] Monolithic Architecture
- [ ] Modular Monolith
- [ ] Microservices Architecture
- [ ] Layered Architecture
- [ ] Service-Oriented Architecture
- [ ] API Gateway
- [ ] Reverse Proxy
- [ ] Load Balancing
- [ ] Horizontal Scaling
- [ ] Vertical Scaling
- [ ] Stateless Application
- [ ] Database Scaling
Module 03 — Distributed Systems Fundamentals
- [ ] Distributed System
- [ ] Network Failure
- [ ] Partial Failure
- [ ] Consistency
- [ ] Availability
- [ ] Partition Tolerance
- [ ] CAP Theorem
- [ ] Eventual Consistency
- [ ] Message Queue
- [ ] Event-Driven Architecture
- [ ] Distributed Transactions
- [ ] Saga Pattern Fundamentals
- [ ] Idempotency
- [ ] Retry and Timeout
Module 04 — System Design Components
- [ ] Database Selection
- [ ] Database Replication
- [ ] Read Replica
- [ ] Database Sharding
- [ ] Caching Layer
- [ ] Load Balancer
- [ ] Message Broker
- [ ] Background Workers
- [ ] Object Storage
- [ ] CDN Fundamentals
- [ ] Search Engine Fundamentals
Module 05 — Practical System Design
- [ ] Design an E-commerce Backend
- [ ] Design User Authentication
- [ ] Design Product Catalog
- [ ] Design Shopping Cart
- [ ] Design Order Processing
- [ ] Design Payment System
- [ ] Design Inventory Management
- [ ] Design Notification System
- [ ] Design File Upload System
- [ ] Design Reporting System
Final Output: ShopSphere-এর complete system architecture diagram, API architecture এবং scalability proposal।
🟢 Milestone 20 — Cloud Computing & Infrastructure
Priority 6
Main Goal: Cloud infrastructure-এ Django application deploy, operate এবং maintain করা।
Module 01 — Cloud Fundamentals
- [ ] What Is Cloud Computing?
- [ ] On-Premises vs Cloud
- [ ] IaaS
- [ ] PaaS
- [ ] SaaS
- [ ] Public Cloud
- [ ] Private Cloud
- [ ] Hybrid Cloud
- [ ] Cloud Regions
- [ ] Availability Zones
- [ ] Cloud Networking
Module 02 — Cloud Infrastructure
- [ ] Virtual Machines
- [ ] Cloud Compute
- [ ] Block Storage
- [ ] Object Storage
- [ ] Managed Database
- [ ] Cloud Networking
- [ ] Firewall and Security Groups
- [ ] Domain and DNS
- [ ] Load Balancing
- [ ] Auto Scaling
- [ ] Cloud Backup
- [ ] Cloud Monitoring
Module 03 — Practical Cloud Deployment
- [ ] Cloud VM Setup
- [ ] SSH Configuration
- [ ] Django Deployment
- [ ] PostgreSQL Deployment
- [ ] Managed Database Connection
- [ ] Object Storage for Media
- [ ] Static File Hosting
- [ ] Domain Configuration
- [ ] HTTPS
- [ ] Cloud Backup
- [ ] Monitoring
- [ ] Deployment Troubleshooting
Final Output: একটি cloud-hosted ShopSphere deployment।
🟢 Milestone 21 — Advanced Python & Software Architecture
Priority 7
Main Goal: Professional-level Python programming এবং maintainable software design উন্নত করা।
Module 01 — Advanced Python
- [ ] Python Object Model
- [ ] Iterators
- [ ] Generators
- [ ] Decorators
- [ ] Context Managers
- [ ] Closures
- [ ] First-Class Functions
- [ ] Higher-Order Functions
- [ ] Lambda Functions
- [ ] Type Hints
- [ ] Generic Types
- [ ] Dataclasses
- [ ] Enums
- [ ] Abstract Base Classes
- [ ] Protocols
- [ ] Custom Exceptions
Module 02 — Python Runtime & Concurrency
- [ ] Python Memory Management
- [ ] Reference Counting
- [ ] Garbage Collection
- [ ] GIL Fundamentals
- [ ] Threading
- [ ] Multiprocessing
- [ ] Asyncio
- [ ] Async and Await
- [ ] Coroutine
- [ ] Event Loop
- [ ] I/O-Bound vs CPU-Bound
- [ ] Concurrency vs Parallelism
Module 03 — Software Design Principles
- [ ] SOLID Principles
- [ ] Single Responsibility
- [ ] Open/Closed
- [ ] Liskov Substitution
- [ ] Interface Segregation
- [ ] Dependency Inversion
- [ ] DRY
- [ ] KISS
- [ ] YAGNI
- [ ] Separation of Concerns
- [ ] Dependency Injection
- [ ] Loose Coupling
- [ ] High Cohesion
Module 04 — Design Patterns
- [ ] Factory Pattern
- [ ] Strategy Pattern
- [ ] Adapter Pattern
- [ ] Observer Pattern
- [ ] Decorator Pattern
- [ ] Singleton Pattern
- [ ] Repository Pattern
- [ ] Service Layer Pattern
- [ ] Dependency Injection Pattern
Module 05 — Practical Refactoring
- [ ] Refactor ShopSphere Services
- [ ] Improve Type Hints
- [ ] Refactor Complex Functions
- [ ] Reduce Code Duplication
- [ ] Improve Error Handling
- [ ] Improve Module Organization
- [ ] Add Documentation
- [ ] Review Architecture Decisions
Final Output: Clean, modular এবং maintainable Python/Django codebase।
🟢 Milestone 22 — DSA, Backend Interview & Professional Readiness
Career Preparation
Main Goal: Bangladesh ও international Junior Backend Developer interview-এর জন্য প্রস্তুত হওয়া।
Module 01 — Data Structures & Algorithms
- [ ] Time Complexity
- [ ] Space Complexity
- [ ] Big O Notation
- [ ] Array
- [ ] String
- [ ] Hash Map
- [ ] Hash Set
- [ ] Linked List
- [ ] Stack
- [ ] Queue
- [ ] Deque
- [ ] Binary Search
- [ ] Sorting Algorithms
- [ ] Recursion
- [ ] Two Pointers
- [ ] Sliding Window
- [ ] Tree Fundamentals
- [ ] Binary Search Tree
- [ ] Heap / Priority Queue
- [ ] Graph Fundamentals
- [ ] BFS
- [ ] DFS
Module 02 — Python Interview Preparation
- [ ] Python Fundamentals
- [ ] Mutable vs Immutable
- [ ] List vs Tuple
- [ ] List vs Set
- [ ] Dictionary Internals
- [ ] Shallow vs Deep Copy
- [ ] Decorators
- [ ] Generators
- [ ] Exception Handling
- [ ] OOP
- [ ] Inheritance
- [ ] Polymorphism
- [ ] Encapsulation
- [ ] Abstraction
- [ ] Memory Management
- [ ] GIL Fundamentals
Module 03 — Django Interview Preparation
- [ ] Django Architecture
- [ ] MVT Pattern
- [ ] Models
- [ ] ORM
- [ ] QuerySets
- [ ] Migrations
- [ ] Middleware
- [ ] Signals
- [ ] Transactions
- [ ] Authentication
- [ ] Permissions
- [ ] Class-Based Views
- [ ] Generic Views
- [ ] Service Layer
- [ ] Django Security
- [ ] Django Testing
Module 04 — DRF & Database Interview Preparation
- [ ] REST API
- [ ] Serializers
- [ ] APIView
- [ ] GenericAPIView
- [ ] Mixins
- [ ] ViewSets
- [ ] JWT
- [ ] Authentication vs Authorization
- [ ] HTTP Methods
- [ ] HTTP Status Codes
- [ ] SQL JOIN
- [ ] Database Indexes
- [ ] Normalization
- [ ] Transactions
- [ ] Race Conditions
- [ ] N+1 Query Problem
- [ ] Query Optimization
Module 05 — Practical Backend Coding Challenges
- [ ] Registration API
- [ ] Login API
- [ ] Product CRUD API
- [ ] Pagination
- [ ] Search and Filtering
- [ ] Custom Permission
- [ ] Cart Implementation
- [ ] Order Creation
- [ ] Stock Management
- [ ] Transaction Handling
- [ ] SQL Query Writing
- [ ] Debugging Challenge
- [ ] API Testing Challenge
Module 06 — ShopSphere Project Interview
- [ ] Explain Project Architecture
- [ ] Explain Database Schema
- [ ] Explain Authentication Flow
- [ ] Explain Cart Workflow
- [ ] Explain Checkout Workflow
- [ ] Explain Order Creation
- [ ] Explain Payment Integration
- [ ] Explain Stock Concurrency
- [ ] Explain Service Layer
- [ ] Explain API Security
- [ ] Explain Docker Setup
- [ ] Explain Deployment Architecture
- [ ] Explain Testing Strategy
- [ ] Explain Technical Decisions
Module 07 — Professional Job Preparation
- [ ] Professional GitHub Profile
- [ ] ShopSphere README
- [ ] Project Architecture Diagram
- [ ] Live Project URL
- [ ] Swagger URL
- [ ] Resume / CV
- [ ] LinkedIn Profile
- [ ] GitHub Portfolio
- [ ] Technical English Speaking
- [ ] Mock Interview
- [ ] Behavioral Questions
- [ ] Project Presentation
- [ ] Job Application Strategy
Final Output: Junior Backend Developer Job Application Portfolio এবং Interview Preparation সম্পন্ন।


# 📁 6. Target Project Structure

The following is the planned final project structure. Applications and configuration files will be added as development progresses.

```text
ShopSphere/
│
├── accounts/
├── categories/
├── products/
├── reviews/
├── inventory/
├── carts/
├── wishlist/
├── taxes/
├── shipping/
├── orders/
├── payments/
├── deliveries/
├── notifications/
├── api/
│
├── templates/
├── static/
├── media/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── manage.py

```

---

## 🚀 7. Final Project Vision
By completing the roadmap, ShopSphere should demonstrate the ability to:
- Build and maintain a Django application with clear architecture.
- Model e-commerce entities and relationships.
- Implement authentication, authorization, and role-based access.
- Design reliable cart, checkout, order, inventory, and payment
  workflows.
- Work confidently with PostgreSQL and Django ORM performance.
- Design and document REST APIs.
- Secure APIs with JWT authentication.
- Test business logic, permissions, transactions, and integrations.
- Build asynchronous and real-time features.
- Deploy and operate a Django application using production-oriented
  tools.
- Explain technical decisions, trade-offs, and failure handling.
Important: This final vision describes the intended outcome of the
roadmap. It must not be copied into the project's README as a list of
already completed capabilities.

**From Django Fundamentals to Production-Oriented Backend Engineering.**

---

