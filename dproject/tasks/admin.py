"""
Admin configuration for the tasks app.

Registering models here makes them appear in Django's built-in admin panel
at /admin/. Useful for quickly inspecting and editing data during development.
"""

from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Customise how Tasks are displayed in the admin panel."""

    # Columns shown in the list view
    list_display = ["title", "status", "priority", "due_date", "created_at"]

    # Clickable filters in the right sidebar
    list_filter = ["status", "priority"]

    # Fields that are searched when using the admin search box
    search_fields = ["title", "description"]

    # Default ordering in the admin list (newest first)
    ordering = ["-created_at"]
