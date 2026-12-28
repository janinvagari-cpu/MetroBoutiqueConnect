# MetroBoutiqueConnect

**MetroBoutiqueConnect** is a modular Django fashion retail platform uniting a responsive public storefront (`Home`, `About`, `Costumes`, `Wigs`, `Lingerie`, `Accessories`, `Shoes`, `Store Information`, and `Contact`) with structured back-office operations across 11 dedicated Django applications.

## Public Storefront & Architecture (Week 1 + Week 2)

- **Responsive Storefront Layout**: Two-tier sticky header with global product search (`/products/?q=...`), account links (`Sign In`, `Register`, `Profile`, `Wishlist`, `Bag`, `Orders`, `Staff Portal`), category navigation, mobile toggle drawer, and multi-column footer.
- **Public Storefront Pages (`core`)**:
  - `/` (`core:home`) — Storefront hero, 5 signature fashion categories, seasonal offers, featured arrivals, and registration callouts
  - `/about/` (`core:about`) — Brand introduction, styling philosophy, services, and 11-app architecture overview
  - `/costumes/` (`core:costumes`) — Costumes showcase & fitting guide
  - `/wigs/` (`core:wigs`) — Wigs showcase & cap/lace maintenance guide
  - `/lingerie/` (`core:lingerie`) — Lingerie showcase & delicate silk care guide
  - `/accessories/` (`core:accessories`) — Accessories showcase & material guide
  - `/shoes/` (`core:shoes`) — Shoes showcase & UK sizing/sole care guide
  - `/store-info/` (`core:store_info`) — Flagship showroom location, hours, phone/email, services, and department directory
  - `/contact/` (`core:contact`) — Validated store inquiry form backed by SQLite persistence alongside direct contact details

## Registered Django Apps

| App | Purpose | Route Prefix |
| --- | --- | --- |
| `core` | Public storefront, fashion category pages, store info, contact inquiry form, health check | `/` |
| `accounts` | Custom `User` model, registration, login/logout, profile & avatar upload, role matrix | `/accounts/` |
| `categories` | Fashion product groups, department filtering, staff creation/editing | `/categories/` |
| `products` | Fashion catalog listing, keyword search, filtering, and product detail preview | `/products/` |
| `variants` | Size, color swatch, and SKU variant matrix | `/variants/` |
| `wishlist` | Customer saved fashion items (`@login_required`) | `/wishlist/` |
| `cart` | Session and authenticated shopping bag foundation | `/cart/` |
| `orders` | Customer order history and status foundation (`@login_required`) | `/orders/` |
| `inventory` | Staff-only variant stock and reorder-level monitor | `/inventory/` |
| `promotions` | Seasonal campaigns and promotional codes | `/promotions/` |
| `administration` | Staff & admin operations dashboard and customer inquiry inbox | `/administration/` |

## Setup & Local Development

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   pip install -r requirements.txt
   ```
2. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   Set a strong random `DJANGO_SECRET_KEY` in `.env` (never commit `.env`).
3. Apply migrations and seed Week 1 & Week 2 fashion storefront data:
   ```bash
   python manage.py migrate
   python manage.py seed_week1
   python manage.py seed_week2
   ```
4. Run checks, tests, and the development server:
   ```bash
   python manage.py check
   python manage.py test
   python manage.py runserver
   ```
