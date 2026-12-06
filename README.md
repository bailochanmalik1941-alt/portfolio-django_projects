# Django Portfolio with Login and Registration

Your portfolio project includes user registration, login, logout, and protected portfolio pages. It continues to use Django's built-in authentication system and SQLite.

## 1. Requirements
- Python 3.10 or newer
- VS Code (optional)

## 2. Create and activate a virtual environment

Windows:
```bash
py -m venv venv
venv\Scripts\activate
```

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## 4. Create database tables
The contact-message model needs its initial migration. Run these commands once:
```bash
python manage.py makemigrations portfolio
python manage.py migrate
```

## 5. Start the website
```bash
python manage.py runserver
```
Open http://127.0.0.1:8000/. Visitors are redirected to the login page.

## 6. Register and log in
- Login: http://127.0.0.1:8000/accounts/login/
- Register: http://127.0.0.1:8000/accounts/register/
- After successful registration, the new user is automatically logged in and redirected to the portfolio homepage.
- After successful login, the user is redirected to the requested page or the portfolio homepage.
- Use the **Logout** button in the portfolio header to end the session.

## 7. Portfolio URLs (login required)
- Homepage: http://127.0.0.1:8000/
- Digital Clock: http://127.0.0.1:8000/digital-clock/
- Project detail: http://127.0.0.1:8000/projects/resume-analysis/

All portfolio pages are protected. Login and registration pages remain accessible to visitors who are not signed in. Logout uses a CSRF-protected POST form. Passwords are hashed and validated by Django's authentication framework.

## 8. Optional Django admin
Create an admin account if you also want to use Django admin:
```bash
python manage.py createsuperuser
```
Then visit http://127.0.0.1:8000/admin/. The admin page is optional; normal portfolio login does not require it.

## 9. Run authentication tests
```bash
python manage.py test portfolio
```

## Production note
This is configured for local development. Before deploying publicly, set `DEBUG = False`, use a private environment-based `SECRET_KEY`, configure `ALLOWED_HOSTS`, and configure HTTPS/security settings.
