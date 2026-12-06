from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        print("Task not added.")
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    # index is the position in the tasks list (starting at 0)
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task number.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, t) for i, t in enumerate(tasks) if not t["completed"]]

    if len(pending) == 0:
        print("No pending tasks.")
        return

    print("Pending Tasks:")
    for i, t in pending:
        print(f"{i + 1}. {t['title']} - {t['description']} (Due: {t['due_date']})")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed = sum(1 for t in tasks if t["completed"])
        progress = (completed / len(tasks)) * 100
    return progress