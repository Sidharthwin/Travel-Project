# Find another way from Bangalore

A web app that helps travellers from Bangalore find another way to their destination when the direct train is full. It's a learning project in progress: the search page works, but it doesn't find routes yet.

See the [requirements](docs/REQUIREMENTS.md), [architecture](docs/ARCHITECTURE.md) and [progress](docs/PROGRESS.md).

## Set up (once)
You need Python 3.13. Run these from the project folder:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -c "import secrets; print('DJANGO_SECRET_KEY=' + secrets.token_urlsafe(50)); print('DJANGO_DEBUG=1')" > .env
set -a; source .env; set +a
python manage.py migrate
python manage.py loaddata sample_stations
```

`.env` holds your secret key. Git ignores it, so never commit it.

## Run
In each new terminal:

```bash
source .venv/bin/activate
set -a; source .env; set +a
python manage.py runserver
```

Then open http://localhost:8000/. The stations are sample data.

## Check
```bash
python manage.py test
ruff check .
```
