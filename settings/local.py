from .base import *

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

INSTALLED_APPS.append('debug_toolbar')

MIDDLEWARE.append('debug_toolbar.middleware.DebugToolbarMiddleware')

# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "OPTIONS": {
            "read_default_file": "settings/my.cnf",
        },
    }
}

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True 

INTERNAL_IPS = [
    '127.0.0.1',
]
