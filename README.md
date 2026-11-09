# UniWebDev

Single-page Django portfolio for educational applications, using PostgreSQL and Docker Compose.

## Local development

```bash
cp .env.example .env
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_content
python manage.py runserver
```

Or use Docker:

```bash
cp .env.example .env
docker compose up --build
```

Create an administrator with `python manage.py createsuperuser`, then visit `/admin/` to edit applications, enquiries and meeting types.

## Google Calendar

Create a Google Cloud OAuth web application, enable Google Calendar API, add the value of `GOOGLE_REDIRECT_URI` as an authorised redirect URI, and put the client credentials in `.env`. The booking page at `/book/` then supports the account connection flow. For production, use HTTPS and a persistent encrypted session strategy; the current MVP stores the OAuth token in the signed Django session.

## Production

Set a strong `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, real allowed hosts, CSRF origins, PostgreSQL credentials and SMTP settings. Put the container behind an HTTPS reverse proxy and configure regular PostgreSQL backups.

Run checks with:

```bash
python manage.py check --deploy
python manage.py test
```

