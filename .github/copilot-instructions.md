## Copilot instructions for the JOB Django project

Keep instructions short and actionable. Focus on the project's actual layout and conventions so an AI agent can be productive immediately.

- Project type: single-repo Django project (project package name: `JOB`). Entrypoint: `manage.py`.
- Django version hint: project was created with Django 5.2.5 (see `JOB/settings.py` header).
- Database: SQLite at repository root `db.sqlite3` (configured in `JOB/settings.py`).

Key files and locations (read these first):
- `JOB/settings.py` — primary config: INSTALLED_APPS (only Django defaults), STATICFILES_DIRS -> `static/`, TEMPLATES -> includes a nonstandard `"template"` directory at repo root.
- `JOB/urls.py` — URL patterns are defined at the project package level and point to functions in `JOB/views.py`. Note URLs include `.html` in some paths (e.g. `contact.html/`).
- `JOB/views.py` — function-based views that render templates from the `template/` folder (e.g. `index.html`, `about.html`, `joblist.html`). There are no separate Django apps (models/forms) in the repo.
- `template/` — site HTML templates (project uses this folder name rather than the more common `templates/`).
- `static/` — CSS/JS and third-party front-end libs (bootstrap, owlcarousel, wow.js, etc.).

Developer workflows (commands you'll use):
- Start dev server: `python manage.py runserver` (run from repo root). Use PowerShell on Windows as default shell.
- Migrations: run `python manage.py makemigrations` and `python manage.py migrate` if models are added. The repo currently has no models, but `db.sqlite3` is present.
- Create admin user: `python manage.py createsuperuser`.
- Static files (dev): `STATICFILES_DIRS` already points to `static/`. For production add `collectstatic` and proper STATIC_ROOT configuration.

Project-specific conventions and gotchas:
- Templates folder name is `template` (singular) and is referenced directly in `TEMPLATES['DIRS']`. Use that path when rendering or searching for templates.
- Views live in the project package (`JOB/views.py`) instead of a separated app. When adding features, follow that simple pattern or create a new app and register it in `INSTALLED_APPS`.
- URLs include `.html` for some routes (e.g. `contact.html/`), so be mindful when matching URL strings or writing tests.
- No `requirements.txt` or virtualenv metadata is present. Assume a Python 3.x environment with Django ~5.2.5; add a `requirements.txt` when introducing dependencies.

Integration points and external deps:
- Front-end libs are stored under `static/lib/` (bootstrap, owlcarousel, wow.js, etc.). Edits to front-end behavior typically only touch `static/` and `template/` files.
- No external services or third-party APIs are configured in settings; the app is self-contained.

When modifying the project, be minimal and conservative:
- Preserve `JOB/` as the project package. If you add apps, update `INSTALLED_APPS` and `JOB/urls.py` accordingly.
- Keep template filenames as-is; they are referenced directly by `render(..., '<name>.html')` in `JOB/views.py`.

Examples (explicit patterns from the repo):
- Route -> view -> template: URL `''` maps to `views.HomePage` which calls `render(request, 'index.html')` (see `JOB/urls.py` and `JOB/views.py`).
- Static lookup: CSS is under `static/css/`; templates reference `/static/css/bootstrap.min.css` (confirm paths when editing templates).

If anything here is unclear or you want a different level of detail (tests, CI, or adding apps), tell me which area to expand.
