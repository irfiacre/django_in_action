"""
WSGI config for the Task Manager project.

This module exposes the WSGI callable as 'application'.
It is used by production servers such as Gunicorn or uWSGI.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "taskmanager.settings")

application = get_wsgi_application()
