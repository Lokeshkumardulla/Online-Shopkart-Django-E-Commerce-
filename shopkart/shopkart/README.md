# ShopKart (Django + MySQL)

## 1. MySQL (run in the mysql shell as root)
    CREATE DATABASE shopkart CHARACTER SET utf8mb4;
    CREATE USER 'shopkart'@'localhost' IDENTIFIED BY 'change-me';
    GRANT ALL PRIVILEGES ON shopkart.* TO 'shopkart'@'localhost';

## 2. Setup (Python 3.10+, MySQL 8)
    python -m venv venv
    venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
    pip install -r requirements.txt
    set DB_PASSWORD=change-me      # PowerShell: $env:DB_PASSWORD="change-me"
                                   # Linux/macOS: export DB_PASSWORD=change-me

Ubuntu needs this before pip: sudo apt install python3-dev default-libmysqlclient-dev build-essential pkg-config

## 3. Run
    python manage.py makemigrations accounts products cart orders payments
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py seed
    python manage.py runserver

Store: http://127.0.0.1:8000  Admin: http://127.0.0.1:8000/admin
Add product images in the admin. Password reset emails print in the terminal.

## Structure
config (settings), accounts (users, profile, address), products (catalog, reviews),
cart, orders (checkout, tracking), payments (payment records), templates, static.

## Not included
Razorpay, Django REST Framework, automatic restocking of cancelled orders, automated tests.

## Before deploying
Set DEBUG=0, SECRET_KEY, ALLOWED_HOSTS, real SMTP email, and serve static and media files from a web server.
