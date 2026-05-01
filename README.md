# Simple Library Management System

A basic Django web application where users can register/login and manage books with ownership-based permissions.

## Features

- User registration, login, and logout
- Add, view, edit, and delete books
- Only logged-in users can add/edit/delete books
- Users can only edit/delete their own books
- "Your Books" dashboard
- Book listing with pagination
- Bootstrap UI with a soft pink theme and baby-pink buttons

## Tech Stack

- Python 3.10+
- Django 5.2+
- SQLite (default Django database)
- Bootstrap 5 (via CDN)

## Project Structure

```
Tech_QRT_Internship/
├─ accounts/
│  ├─ forms.py
│  ├─ urls.py
│  └─ views.py
├─ books/
│  ├─ admin.py
│  ├─ forms.py
│  ├─ models.py
│  ├─ urls.py
│  └─ views.py
├─ library_system/
│  ├─ settings.py
│  └─ urls.py
├─ static/
│  └─ css/styles.css
├─ templates/
│  ├─ accounts/
│  ├─ books/
│  └─ base.html
├─ manage.py
└─ README.md
```

## Setup and Run

1. Open terminal in the project folder:

   ```powershell
   cd d:\Tech_QRT_Internship
   ```

2. (Recommended) Create and activate virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

3. Install dependencies:

   ```powershell
   pip install django
   ```

4. Run migrations:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

5. (Optional) Create admin user:

   ```powershell
   python manage.py createsuperuser
   ```

6. Start server:

   ```powershell
   python manage.py runserver
   ```

7. Open in browser:

- App: <http://127.0.0.1:8000/>
- Register: <http://127.0.0.1:8000/accounts/register/>
- Login: <http://127.0.0.1:8000/accounts/login/>
- Admin: <http://127.0.0.1:8000/admin/>

## Main URLs

- `/` -> Your Books dashboard
- `/books/` -> All books
- `/books/add/` -> Add book
- `/books/<id>/edit/` -> Edit own book
- `/books/<id>/delete/` -> Delete own book
- `/accounts/register/` -> Register
- `/accounts/login/` -> Login
- `/accounts/logout/` -> Logout

## Permission Rules

- Anonymous users cannot add/edit/delete books.
- Logged-in users can add books.
- Logged-in users can edit/delete only books they own.

## UI Theme

- Soft pink background gradient
- Pink navbar
- Light baby-pink buttons across the app

## Notes

- Default database is SQLite (`db.sqlite3`).
- If CSS changes do not appear, do a hard refresh: `Ctrl + F5`.
