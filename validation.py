from datetime import datetime


def validate_task_title(title):
    """Return True if the title is valid, otherwise raise a ValueError with a message."""
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Task title must be 100 characters or fewer.")
    return True


def validate_task_description(description):
    """Return True if the description is valid, otherwise raise a ValueError with a message."""
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Task description must be 500 characters or fewer.")
    return True


def validate_due_date(due_date):
    """Return True if the due date is a real date in YYYY-MM-DD format, otherwise raise a ValueError."""
    if not isinstance(due_date, str) or len(due_date) != 10:
        raise ValueError("Due date must be in YYYY-MM-DD format (e.g. 2024-06-26).")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be a real date in YYYY-MM-DD format (e.g. 2024-06-26).")
    return True