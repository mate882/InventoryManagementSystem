# Inventory Management System

A Django-based inventory management web application for managing products, stock, and inventory operations.

## Overview

This project is a full-stack web application built with **Python and Django**.

The system provides a web interface for managing inventory and keeping track of products and stock-related information.

The project was built to strengthen my backend development skills and gain practical experience building a complete Django application.

## Technologies

* Python
* Django
* HTML
* CSS
* JavaScript
* SQLite
* Git
* GitHub

## Features

* Product management
* Inventory management
* Add and manage products
* Update product information
* Track available stock
* Database-backed inventory data
* Django forms
* Server-side validation
* CRUD operations
* Web-based management interface

## How It Works

The application provides an interface for managing inventory through the Django web application.

Users can:

1. Add products to the inventory.
2. View existing products.
3. Update product information.
4. Manage stock-related information.
5. Remove products when necessary.

The application stores inventory data in the database and uses Django to handle the backend logic and web requests.

## Installation

### 1. Clone the Repository

```bash id="x7j4te"
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd InventoryManagementSystem
```

### 2. Create a Virtual Environment

```bash id="b3w8az"
python -m venv venv
```

Activate it:

**macOS / Linux**

```bash id="t1c9kq"
source venv/bin/activate
```

**Windows**

```bash id="q0d8zn"
venv\Scripts\activate
```

### 3. Install Dependencies

Install Django and the project's required dependencies:

```bash id="m0pq4x"
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash id="d7f3qa"
python manage.py migrate
```

### 5. Create a Superuser

To access the Django administration panel:

```bash id="r5v8hc"
python manage.py createsuperuser
```

Follow the prompts to create your administrator account.

### 6. Start the Development Server

```bash id="s4x2nm"
python manage.py runserver
```

Open the application in your browser:

```text id="p8y6wd"
http://127.0.0.1:8000/
```

## No Environment Configuration Required

Unlike some of my other Django projects, this project does **not require private email credentials or other `.env` configuration for the standard local setup**.

The project can be cloned and run locally after installing its required dependencies and applying the database migrations.

## Project Structure

The project follows a standard Django application structure.

```text id="v2q9kf"
InventoryManagementSystem/
├── manage.py
├── requirements.txt
├── project/
├── application/
├── templates/
├── static/
└── ...
```

> The exact application and directory names may vary depending on the current repository structure.

## What I Built

This project gave me practical experience designing and implementing a database-driven web application with Django.

I worked with:

* Django project architecture
* Django applications
* Models
* Database relationships
* CRUD operations
* Forms
* Views
* Templates
* Database management
* Server-side validation
* Backend business logic
* Git and GitHub

## Project Status

**Completed educational/backend project.**

The project is available as source code and can be run locally without private environment variables.

## Running the Project

Quick setup:

```bash id="y1k4cp"
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd InventoryManagementSystem

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

For Windows, activate the virtual environment with:

```bash id="c6m9sz"
venv\Scripts\activate
```

## License

This project is available for educational and portfolio purposes.
