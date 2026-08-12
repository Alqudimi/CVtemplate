# CV Template Management Portal

A Flask application for presenting and managing a curriculum vitae through a public profile page and an authenticated administration area. The application stores profile content in SQLite using SQLAlchemy and protects administrative forms with Flask-Login and CSRF protection.

## Features

The data model includes contact information, a professional summary, education, projects, and categorized skills. Administrators can sign in, manage portfolio content, and display the resulting CV through Jinja templates.

## Requirements

Python 3.9 or newer is recommended. Install the dependencies from `requirements.txt`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Configuration

Create a local `.env` file and set a strong value for `SESSION_SECRET`:

```dotenv
SESSION_SECRET=replace-with-a-long-random-value
```

Do not commit the `.env` file or production secrets.

## Run locally

```bash
python init_data.py
python app.py
```

Open the local address printed by Flask. The application uses `cv.db` as its SQLite database. Run `init_data.py` only when you intentionally want to initialize or seed the local database.

## Main routes and modules

| Area | Location |
| --- | --- |
| Public CV | `templates/index.html` and the `/` route |
| Administrator login | `templates/admin_login.html` and `/admin/login` |
| Administration dashboard | `templates/admin_dashboard.html` |
| Application and data models | `app.py` |
| Initial data | `init_data.py` |

## Security notes

Use a unique production secret, restrict administrator access, enable HTTPS, and replace the development SQLite setup with an appropriately protected database when deploying publicly.
