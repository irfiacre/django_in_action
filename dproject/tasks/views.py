"""
Views for the tasks app.

Each view function receives an HTTP request and returns an HTTP response.
Django's class-based views (CBVs) are used here because they reduce
boilerplate for common CRUD patterns.
"""

from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import TaskForm
from .models import Task


class TaskListView(ListView):
    """
    Display a paginated list of all tasks.

    Supports optional filtering by status, priority, and a search keyword
    passed as query parameters, e.g.:
        /?status=todo&priority=high&q=report
    """

    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"   # Name used in the template to access the queryset
    paginate_by = 10                # Show 10 tasks per page

    def get_queryset(self):
        """Return a filtered and searched queryset based on GET parameters."""
        qs = super().get_queryset()  # Start with the default (all tasks, ordered by Meta.ordering)

        # --- Filter by status ---
        status = self.request.GET.get("status")
        if status in dict(Task.STATUS_CHOICES):
            qs = qs.filter(status=status)

        # --- Filter by priority ---
        priority = self.request.GET.get("priority")
        if priority in dict(Task.PRIORITY_CHOICES):
            qs = qs.filter(priority=priority)

        # --- Keyword search across title and description ---
        query = self.request.GET.get("q", "").strip()
        if query:
            # Q objects allow OR queries; icontains = case-insensitive substring match
            qs = qs.filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )

        return qs

    def get_context_data(self, **kwargs):
        """Inject extra data into the template context."""
        context = super().get_context_data(**kwargs)

        # Pass filter values back to the template so the UI can reflect
        # the active filters in the filter form.
        context["current_status"]   = self.request.GET.get("status", "")
        context["current_priority"] = self.request.GET.get("priority", "")
        context["current_q"]        = self.request.GET.get("q", "")

        # Counts per status for the summary cards at the top of the page
        context["count_todo"]        = Task.objects.filter(status=Task.STATUS_TODO).count()
        context["count_in_progress"] = Task.objects.filter(status=Task.STATUS_IN_PROGRESS).count()
        context["count_done"]        = Task.objects.filter(status=Task.STATUS_DONE).count()

        # Expose choices so the filter dropdowns can be rendered dynamically
        context["status_choices"]   = Task.STATUS_CHOICES
        context["priority_choices"] = Task.PRIORITY_CHOICES

        return context


class TaskDetailView(DetailView):
    """
    Display all details for a single task.
    URL: /tasks/<pk>/
    """

    model = Task
    template_name = "tasks/task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    """
    Render a form to create a new task and handle form submission.
    URL: /tasks/new/
    """

    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"

    # Redirect to the task list after a successful create
    success_url = reverse_lazy("task-list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Tell the template whether we are creating or editing
        context["form_title"] = "Create New Task"
        context["submit_label"] = "Create Task"
        return context


class TaskUpdateView(UpdateView):
    """
    Render a pre-filled form to edit an existing task.
    URL: /tasks/<pk>/edit/
    """

    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"

    # After a successful update, go to the detail page for that task
    def get_success_url(self):
        return reverse_lazy("task-detail", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form_title"] = f'Edit Task: {self.object.title}'
        context["submit_label"] = "Save Changes"
        return context


class TaskDeleteView(DeleteView):
    """
    Ask the user to confirm deletion of a task.
    URL: /tasks/<pk>/delete/

    GET  → shows confirmation page
    POST → deletes the task and redirects
    """

    model = Task
    template_name = "tasks/task_confirm_delete.html"
    context_object_name = "task"
    success_url = reverse_lazy("task-list")
