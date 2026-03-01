from django.urls import path
from . import views

urlpatterns = [
    # Home / task list
    path(
        "",
        views.TaskListView.as_view(),
        name="task-list",           # Named URL — used with {% url 'task-list' %} in templates
    ),

    # Create a new task
    path(
        "tasks/new/",
        views.TaskCreateView.as_view(),
        name="task-create",
    ),

    # View details of a specific task  (<pk> = primary key integer)
    path(
        "tasks/<int:pk>/",
        views.TaskDetailView.as_view(),
        name="task-detail",
    ),

    # Edit an existing task
    path(
        "tasks/<int:pk>/edit/",
        views.TaskUpdateView.as_view(),
        name="task-edit",
    ),

    # Delete a task (shows confirmation page on GET, deletes on POST)
    path(
        "tasks/<int:pk>/delete/",
        views.TaskDeleteView.as_view(),
        name="task-delete",
    ),
]
