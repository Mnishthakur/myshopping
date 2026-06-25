# MyShopping - E-Commerce Platform

A full-featured e-commerce web application built with Django, featuring a Myntra-inspired UI design. Users can browse products, manage a shopping cart, register/login, and place orders with Stripe payment integration.

---

## Features

### User Authentication
- User registration with form validation
- Login / Logout (POST-based logout for security)
- User profile page with account info and recent orders
- Protected routes for cart and checkout

### Product Catalog
- Product listing with category filter chips
- Full-text search across product names and descriptions
- Product detail page with images, ratings, stock info, and related products
- Category-based browsing (Electronics, Clothing, Books, Home & Garden)
- Admin panel to manage products and categories

### Shopping Cart
- Add to cart / Remove from cart
- Update quantity with +/- controls
- Cart summary with price breakdown (MRP, discount, shipping)
- Works for both logged-in users and anonymous sessions

### Checkout & Payment
- Delivery address form
- Order summary sidebar
- Stripe PaymentIntent integration for card payments
- Graceful fallback to demo mode if Stripe is not configured
- Order confirmation page
- Order history with status tracking

### Admin Panel
- Full Django admin for Products, Categories, Orders, Carts
- Inline order items in Order admin
- Editable price, stock, and availability fields
- Prepopulated slug fields

### UI/UX
- Myntra-inspired design with pink/orange theme
- Responsive layout (4-column grid on desktop, 2-column on mobile)
- Sticky navbar with search, dropdown menus, and profile menu
- Product cards with hover effects and wishlist buttons
- Toast-style success/error/warning messages

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.2 |
| Database | SQLite3 (default) |
| Frontend | HTML5, CSS3, Vanilla JS |
| Payments | Stripe (test mode) |
| Image Handling | Pillow |
| Font | Google Fonts (Assistant) |

---

## Project Structure

```
myproject/
├── manage.py                    # Django management script
├── db.sqlite3                   # SQLite database
├── README.md
│
├── myshopping/                  # Project configuration
│   ├── settings.py              # Django settings (Stripe, apps, static, media)
│   ├── urls.py                  # Root URL configuration
│   ├── wsgi.py                  # WSGI entry point
│   └── asgi.py                  # ASGI entry point
│
├── shop/                        # Product catalog app
│   ├── models.py                # Category, Product models
│   ├── views.py                 # Product list, detail, category views
│   ├── urls.py                  # Shop URL routes
│   ├── admin.py                 # Category & Product admin
│   ├── templates/shop/          # product_list, product_detail, category_detail
│   └── management/commands/
│       └── seed.py              # Seed database with sample products
│
├── cart/                        # Shopping cart app
│   ├── models.py                # Cart, CartItem models
│   ├── views.py                 # Cart CRUD operations
│   ├── urls.py                  # Cart URL routes
│   ├── admin.py                 # Cart admin
│   └── templates/cart/          # cart_detail
│
├── checkout/                    # Checkout & payment app
│   ├── models.py                # Order, OrderItem models
│   ├── views.py                 # Checkout, payment, order success/history
│   ├── urls.py                  # Checkout URL routes
│   ├── admin.py                 # Order admin with inline items
│   └── templates/checkout/      # checkout, payment, success, history
│
├── accountsapp/                 # User authentication app
│   ├── models.py                # (uses Django's User model)
│   ├── forms.py                 # RegisterForm (extends UserCreationForm)
│   ├── views.py                 # Register, login, logout, profile views
│   ├── urls.py                  # Auth URL routes
│   └── templates/accounts/      # login, register, profile
│
├── templates/                   # Global templates
│   └── base.html                # Base template with navbar & footer
│
├── static/                      # Static files
│   └── css/
│       └── style.css            # Myntra-style CSS (275+ lines)
│
└── media/                       # User-uploaded media
    └── products/                # Product images
```

---

## Installation

### Prerequisites
- Python 3.8+
- pip

### Steps

```bash
# Clone the repository
git clone <repository-url>
cd myproject

# Install dependencies
pip install django pillow stripe

# Run migrations
python manage.py migrate

# Seed database with sample products
python manage.py seed

# Create admin superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`

---

## URL Routes

| URL | View | Description |
|-----|------|-------------|
| `/` | `shop:product_list` | Home - all products |
| `/product/<slug>/` | `shop:product_detail` | Product detail page |
| `/category/<slug>/` | `shop:category_detail` | Products by category |
| `/cart/` | `cart:cart_detail` | Shopping cart |
| `/cart/add/<id>/` | `cart:add_to_cart` | Add item to cart |
| `/cart/remove/<id>/` | `cart:remove_from_cart` | Remove item from cart |
| `/cart/update/<id>/` | `cart:update_cart` | Update item quantity |
| `/accounts/register/` | `accounts:register` | User registration |
| `/accounts/login/` | `accounts:login` | User login |
| `/accounts/profile/` | `accounts:profile` | User profile |
| `/accounts/logout/` | `accounts:logout` | User logout (POST) |
| `/checkout/` | `checkout:checkout` | Checkout page |
| `/checkout/success/<id>/` | `checkout:order_success` | Order confirmation |
| `/checkout/history/` | `checkout:order_history` | Order history |
| `/admin/` | Django Admin | Admin panel |

---

## Stripe Configuration

To enable real payments, set your Stripe test keys:

```bash
export STRIPE_PUBLISHABLE_KEY=pk_test_your_key_here
export STRIPE_SECRET_KEY=sk_test_your_key_here
```

Or update `myshopping/settings.py`:

```python
STRIPE_PUBLISHABLE_KEY = 'pk_test_your_key_here'
STRIPE_SECRET_KEY = 'sk_test_your_key_here'
```

Without Stripe keys, the app runs in **demo mode** — orders are created and marked as paid automatically.

---

## Sample Data

Run the seed command to populate the database:

```bash
python manage.py seed
```

This creates:
- **4 categories**: Electronics, Clothing, Books, Home & Garden
- **15 products** across all categories with descriptions, prices, and stock levels

---

## Database Models

### Category
| Field | Type | Description |
|-------|------|-------------|
| name | CharField | Category name |
| slug | SlugField | URL-friendly identifier |
| description | TextField | Optional description |

### Product
| Field | Type | Description |
|-------|------|-------------|
| category | ForeignKey | Links to Category |
| name | CharField | Product name |
| slug | SlugField | URL-friendly identifier |
| description | TextField | Product description |
| price | DecimalField | Product price |
| image | ImageField | Product image (optional) |
| stock | PositiveIntegerField | Available stock |
| available | BooleanField | Visibility toggle |
| created_at | DateTimeField | Auto-set on creation |
| updated_at | DateTimeField | Auto-set on save |

### Cart
| Field | Type | Description |
|-------|------|-------------|
| user | OneToOneField | Links to User (optional) |
| session_key | CharField | For anonymous users |
| created_at | DateTimeField | Auto-set on creation |
| updated_at | DateTimeField | Auto-set on save |

### CartItem
| Field | Type | Description |
|-------|------|-------------|
| cart | ForeignKey | Links to Cart |
| product | ForeignKey | Links to Product |
| quantity | PositiveIntegerField | Item quantity |

### Order
| Field | Type | Description |
|-------|------|-------------|
| user | ForeignKey | Links to User |
| full_name | CharField | Customer name |
| email | EmailField | Customer email |
| address | TextField | Delivery address |
| city | CharField | City |
| postal_code | CharField | Postal code |
| phone | CharField | Phone number |
| status | CharField | pending/paid/shipped/delivered/cancelled |
| stripe_payment_intent | CharField | Stripe payment ID |
| total_amount | DecimalField | Order total |
| created_at | DateTimeField | Auto-set on creation |

### OrderItem
| Field | Type | Description |
|-------|------|-------------|
| order | ForeignKey | Links to Order |
| product | ForeignKey | Links to Product |
| price | DecimalField | Price at time of purchase |
| quantity | PositiveIntegerField | Item quantity |

---

## Admin Access

1. Create a superuser: `python manage.py createsuperuser`
2. Navigate to `http://127.0.0.1:8000/admin/`
3. Manage Products, Categories, Orders, Carts, and Users

---

## Development

```bash
# Run with debug mode
python manage.py runserver

# Run tests
python manage.py test

# Check for issues
python manage.py check

# Make migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

---


