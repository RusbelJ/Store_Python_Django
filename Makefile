runserver:
	python manage.py runserver --settings=settings.local

runserverproduccion:
	python manage.py runserver --settings=settings.prod

migrate:
	python manage.py migrate --settings=settings.local

makemigrations:
	python manage.py makemigrations productos --settings=settings.local

createsuperuser:
	python manage.py createsuperuser --settings=settings.local

runserver-prod:
	python manage.py runserver --settings=settings.prod