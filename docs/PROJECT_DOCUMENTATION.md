# Project documentation

## Architecture

The application is a Flask monolith with Jinja templates, SQLAlchemy models, Flask-Login authentication, and CSRF protection. SQLite is used by default through the `cv.db` database.

## Data model

The current models cover administrators, contacts, summaries, education records, projects, and skill categories. Ordering fields are used to control how portfolio content is presented.

## Administrative workflow

Administrators authenticate through `/admin/login`, manage content through the dashboard, and sign out through the protected logout route. Set `SESSION_SECRET` before starting the application and use a strong, unique value in production.

## Testing and deployment

Add tests for authentication, authorization, CSRF handling, CRUD operations, and template rendering before deployment. Use a production WSGI server, a protected database, HTTPS, and secure cookie settings.
