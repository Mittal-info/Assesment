# Spine & Stride Physio

**Live website:** Add your PythonAnywhere URL here after deployment.

A Django + MySQL physiotherapy booking application for Spine & Stride Physio, Vastrapur, Ahmedabad. It includes package pricing rules, patient booking, staff booking-status updates, service management, search and statistics.

## Features

- Three treatment types and six starter services.
- Python pricing package with a custom exception, phone regex validation and append-only log.
- Patient booking form with phone, date, quantity and home-visit validation.
- Booking search and per-treatment statistics.
- Staff login, service add/edit/delete permissions and AJAX booking-status updates.
- Responsive Bootstrap 5 layout.

## Folder structure

- `manage.py` — Django command-line entry point.
- `spine_stride/` — Django project settings and URLs.
- `clinic/` — models, forms, views, admin and setup command.
- `rules/` — reusable pricing and validation package.
- `try_rules.py` — standalone T1–T4 rules demonstration.
- `templates/` and `static/` — HTML and CSS.

## Run locally (Windows PowerShell)

1. Extract the ZIP and open this folder in VS Code.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv myenv
   .\myenv\Scripts\Activate.ps1
   ```

3. Install packages:

   ```powershell
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and update the values. For the assessment, configure your local MySQL database and credentials. If `DB_NAME` is left unset, the project uses SQLite for initial practice only.
5. Create the MySQL database (example):

   ```sql
   CREATE DATABASE spine_stride_db CHARACTER SET utf8mb4;
   ```

6. Run migrations and create starter data:

   ```powershell
   python manage.py makemigrations clinic
   python manage.py migrate
   python manage.py setup_demo
   ```

   `setup_demo` creates the three treatment types, six services, the `Staff` group and the `staff_demo` user. Set `STAFF_DEMO_PASSWORD` in `.env` first. The demo user's username is `staff_demo`.

7. Start the website:

   ```powershell
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/`.

## Rules package test

Run:

```powershell
python try_rules.py
```

Expected output includes:

- T1: Rs. 1,800.00
- T2: Rs. 3,240.00
- T3: Rs. 2,650.00
- T4: Rejected: Home visits are only for post-surgery rehab.

Each run appends four lines to `rules_log.txt`.

## Staff login

- Username: `staff_demo`
- Password: the value you chose for `STAFF_DEMO_PASSWORD` in `.env`

The setup command grants the Staff group add/change/delete permissions for services. The staff user also has Django's `is_staff` flag so they can access the Django admin if needed.

## Environment variables (names only)

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `STAFF_DEMO_PASSWORD`

Never commit `.env` or real passwords to GitHub.

## Assessment test checklist

Run the supplied T1–T10 tests in the assessment brief. Use tomorrow's date for bookings. The staff status endpoint accepts JSON such as `{"status":"Cancelled"}` and requires the CSRF header.

## PythonAnywhere deployment notes

1. Push this repository to GitHub and create a PythonAnywhere web app.
2. Create the MySQL database in PythonAnywhere and put its database name, username, password and host in the WSGI environment/settings configuration.
3. Install `requirements.txt` in the PythonAnywhere virtualenv.
4. Run `python manage.py migrate` and `python manage.py setup_demo` using the deployed environment.
5. Run `python manage.py collectstatic --noinput`.
6. Configure the WSGI file to use `spine_stride.wsgi.application`, set `DJANGO_SETTINGS_MODULE`, `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS` for your PythonAnywhere domain.
7. Reload the web app and test the site on mobile and desktop.

**Important:** This ZIP is a complete starter implementation, but it has not been deployed to your PythonAnywhere account. Add your own credentials, run migrations, and complete the live T1–T10 checks before submitting.
