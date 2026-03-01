#!/usr/bin/.env python
"""
Django's command-line utility for administrative tasks.
Usage:
    python manage.py runserver       - Start the dev server
    python manage.py makemigrations  - Generate migration files from model changes
    python manage.py migrate         - Apply migrations to the database
    python manage.py createsuperuser - Create an admin user
"""
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "taskmanager.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Make sure it's installed: pip install -r requirements.txt"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
