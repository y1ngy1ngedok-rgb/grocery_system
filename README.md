# Greenledger — Grocery Store Management System

A Django + MySQL transactional web app for running daily grocery-store
operations: inventory, stock purchases, sales, employee attendance, and
financial reporting, with Admin and Employee roles.

Frontend is plain server-rendered HTML/CSS/JS (Django templates) — no
frontend framework or build step required. Charts use Chart.js via CDN.

## Features

- **Dashboard** — today's income/expenses/profit, inventory value, low-stock
  alerts, and a 7-day sales trend chart.
- **Inventory** — add/edit/delete/search products, categories, low-stock
  threshold per product.
- **Stock Purchases** — record a purchase with multiple line items; inventory
  is increased automatically.
- **Sales** — record a sale with multiple line items; inventory is decreased
  automatically (with a check that you can't sell more than is in stock).
- **Attendance** — employees check in / check out; hours worked are
  calculated automatically.
- **Financial Reports** — daily / monthly / yearly income, expenses (stock
  purchase cost + other operating expenses), and profit, with CSV export.
- **Roles** — Admins have full access; Employees can record attendance,
  sales, and purchases, and view inventory, but can't manage users, delete
  records, or see financial reports/settings.

## Project layout

```
grocery_system/
├── config/          # settings, root urls
├── accounts/         # custom User model (role field), auth, employee mgmt
├── inventory/         # Product, Category
├── purchases/         # Purchase, PurchaseItem (+ signal: increases stock)
├── sales/              # Sale, SaleItem (+ signal: decreases stock)
├── attendance/         # Attendance (check-in/check-out)
├── finance/            # Expense + report calculations/CSV export
├── dashboard/           # Home dashboard view
├── templates/            # All HTML templates (base.html + per-app)
└── static/                # css/style.css, js/main.js
```

## Setup

1. **Create a virtual environment and install dependencies**

   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

   `mysqlclient` needs MySQL's dev headers installed on your system first
   (e.g. `sudo apt install default-libmysqlclient-dev build-essential
   pkg-config` on Ubuntu, or `brew install mysql-client pkg-config` on
   macOS).

2. **Create the MySQL database**

   ```sql
   CREATE DATABASE grocery_store CHARACTER SET utf8mb4;
   ```

3. **Configure environment variables**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` with your real `SECRET_KEY` and MySQL credentials.

   > Testing without MySQL installed? Swap the `DATABASES` `ENGINE` in
   > `config/settings.py` to `django.db.backends.sqlite3` with
   > `NAME: BASE_DIR / 'db.sqlite3'` to get running instantly.

4. **Run migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an admin account**

   ```bash
   python manage.py createsuperuser
   ```

   Superusers automatically get full in-app Admin access (dashboard,
   reports, employee management), regardless of their `role` field. To make
   a regular employee account an Admin instead, set their **Role** to
   "Admin" from Employees → Edit, or via `/admin/`.

6. **Run the dev server**

   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/` and log in.

## Notes & next steps

- **AI features** (stock-out prediction, sales forecasting, restock
  recommendations, slow-mover detection, auto-summaries, a chatbot) are not
  wired up yet. The data model (Product, Sale, Purchase, Expense) is shaped
  to make these straightforward to add later — e.g. a scheduled job that
  reads recent `SaleItem` history per product and calls an LLM or forecasting
  library, surfaced as a new `dashboard` widget or a `finance`/`inventory`
  view.
- Editing purchases/sales after they're saved is intentionally not exposed
  in the UI (only create + delete) so that stock adjustments stay simple and
  auditable — deleting a purchase/sale reverses its stock effect via signals
  in `purchases/signals.py` and `sales/signals.py`.
- Static files: run `python manage.py collectstatic` before deploying
  behind a real webserver.
- This was hand-written without a live Django install available in the
  build environment, so run `python manage.py check` after installing
  dependencies as a first smoke test.
