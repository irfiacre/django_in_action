"""
Forms for the tasks app.

ModelForm automatically creates form fields from the model definition,
saving you from duplicating field declarations.
"""

from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """
    Form used for both creating and editing a Task.

    All fields are sourced from the Task model; only the ones listed in
    Meta.fields are shown to the user.
    """

    class Meta:
        model = Task
        fields = ["title", "description", "status", "priority", "due_date"]

        # Override the default widgets to apply Bootstrap CSS classes and
        # other HTML attributes for a better look and feel.
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter task title…",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Describe the task (optional)…",
            }),
            "status": forms.Select(attrs={
                "class": "form-select",
            }),
            "priority": forms.Select(attrs={
                "class": "form-select",
            }),
            # 'date' type renders a native browser date-picker
            "due_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
        }

        labels = {
            "due_date": "Due Date (optional)",
        }
