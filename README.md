# Restaurant Kitchen Service

A Django web application for managing a restaurant kitchen's menu, dish categories, and cooks. Built with class-based views, a custom user model, authentication guards on write operations, and Bootstrap 4 + `django-crispy-forms`.

## Features

- **Custom User Model (`Cook`)**: Extends `AbstractUser` with `years_of_experience` and is configured via `AUTH_USER_MODEL`.
- **Menu & Categories**: Full CRUD workflows (list, detail, create, update, delete) for `Dish`, `Cook`, and `DishType`, plus dish search by name and pagination.
- **Cook Assignment**: Assign or remove the currently authenticated cook on a dish's detail page.
- **Dashboard & Session Counter**: Overview counts for dishes, cooks, and dish types, plus a per-session visit counter.
- **Access Control**: Write/management views and cook assignment actions require login (`LoginRequiredMixin`), and action buttons are hidden from unauthenticated visitors.
- **UI & Admin**: Bootstrap 4 sidebar/topbar layout, `crispy-bootstrap4` forms, and customized Django Admin interfaces.

## Database Structure

- `DishType`: `name` (unique)
- `Cook` (`AbstractUser`): `username`, `email`, `password`, `first_name`, `last_name`, `years_of_experience`
- `Dish`: `name`, `description`, `price`, `dish_type` (FK -> `DishType`), `cooks` (M2M -> `Cook`)

See the draw.io ERD diagram attached to the PR / repository for the full schema.

## Setup & Installation

1. **Clone the repository and enter the project directory**
   ```bash
   git clone git@github.com:Sontsevolosa/restaurant-kitchen-service.git
   cd restaurant-kitchen-service
2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
4. **Create your .env file from .env.sample**
   ```bash
   cp .env.sample .env
5. **Apply database migrations**
   ```bash
   python manage.py migrate
6. **Create an admin / cook superuser**
   ```bash
   python manage.py createsuperuser
7. **Run the development server**
   ```bash
   python manage.py runserver

Open http://127.0.0.1:8000/ in your browser, or http://127.0.0.1:8000/admin/ for the Django Admin panel.

## Deployed application

You can find the deployed application here: https://kitchen-service-q0o9.onrender.com/

For getting access to the app, please use these credentials:
```bash
username: admin
password: admin12345