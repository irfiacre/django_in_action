"""
Root URL configuration for the Task Manager project.

All HTTP requests come through here first.
Django matches the URL against each pattern in order and
dispatches to the matching view or sub-router.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Built-in Django admin panel — available at /admin/
    path("admin/", admin.site.urls),

    # Delegate all URLs that start with '/' to the tasks app router.
    # Using an empty prefix ('') puts task URLs at the root of the site.
    path("", include("tasks.urls")),
]
