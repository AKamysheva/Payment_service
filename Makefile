install:
	poetry install

migrations:
    poetry run python manage.py makemigrations

migrate:
	poetry run python manage.py migrate

run:
	poetry run python manage.py runserver 0.0.0.0:8050

celery:
	poetry run celery -A payment_service worker -l info

test:
	poetry run python manage.py test