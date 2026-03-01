from django.db import models
from django.utils import timezone


class Task(models.Model):
    """
    Represents a single task in the task management system.
    """

    # ----- Status choices -----
    STATUS_TODO = "todo"
    STATUS_IN_PROGRESS = "in_progress"
    STATUS_DONE = "done"

    STATUS_CHOICES = [
        (STATUS_TODO, "To Do"),
        (STATUS_IN_PROGRESS, "In Progress"),
        (STATUS_DONE, "Done")
    ]

    # ----- Priority choices -----
    PRIORITY_LOW    = "low"
    PRIORITY_MEDIUM = "medium"
    PRIORITY_HIGH   = "high"

    PRIORITY_CHOICES = [
        (PRIORITY_LOW,    "Low"),
        (PRIORITY_MEDIUM, "Medium"),
        (PRIORITY_HIGH,   "High"),
    ]

    title = models.CharField(
        max_length=200,
        help_text="Brief summary of the task (max 200 characters).",
    )

    description = models.TextField(
        blank=True,     # Allowed to be empty in forms
        default="",
        help_text="Detailed description of what needs to be done.",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_TODO,
        db_index=True,  # Index for faster filtering by status
        help_text="Current stage of the task.",
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_MEDIUM,
        db_index=True,
        help_text="Priority level for this task.",
    )

    due_date = models.DateField(
        null=True,      # NULL is stored in the database when not set
        blank=True,     # Allowed to be empty in forms
        help_text="Optional deadline for the task.",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,  # Set once on creation, never changed
    )

    updated_at = models.DateTimeField(
        auto_now=True,      # Updated every time .save() is called
    )

    class Meta:
        # Default ordering: overdue/urgent tasks first, then by creation date
        ordering = ["due_date", "-created_at"]
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    @property
    def is_overdue(self):
        """Return True if the task has a due date that has already passed."""
        if self.due_date and self.status != self.STATUS_DONE:
            return self.due_date < timezone.now().date()
        return False

    @property
    def priority_badge_class(self):
        """Return a Bootstrap badge CSS class matching the task priority."""
        return {
            self.PRIORITY_LOW:    "bg-secondary",
            self.PRIORITY_MEDIUM: "bg-warning text-dark",
            self.PRIORITY_HIGH:   "bg-danger",
        }.get(self.priority, "bg-secondary")

    @property
    def status_badge_class(self):
        """Return a Bootstrap badge CSS class matching the task status."""
        return {
            self.STATUS_TODO: "bg-secondary",
            self.STATUS_IN_PROGRESS: "bg-primary",
            self.STATUS_DONE: "bg-success",
        }.get(self.status, "bg-secondary")

    def __str__(self):
        # Used in the Django admin and anywhere the object is printed
        return self.title
