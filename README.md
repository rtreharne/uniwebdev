# UniWebDev

Single-page Django profile site for Dr. Robert Treharne (School of Biosciences, University of Liverpool), with a tools showcase and contact form, using PostgreSQL and Docker Compose.

## Local development

```bash
cp .env.example .env
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Or use Docker:

```bash
cp .env.example .env
docker compose up --build
```

Create an administrator with `python manage.py createsuperuser`, then visit `/admin/` to read enquiries.

For development, add the override file so that edits show up on a browser refresh without rebuilding, then visit http://localhost:8015:

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up
```

Rebuild (add `--build`) after changing `requirements.txt` or the `Dockerfile`. Do not use the override in production.

## Production

Set a strong `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, real allowed hosts, CSRF origins, PostgreSQL credentials and SMTP settings. Put the container behind an HTTPS reverse proxy and configure regular PostgreSQL backups.

Run checks with:

```bash
python manage.py check --deploy
python manage.py test
```

