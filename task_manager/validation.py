from datetime import datetime


def validate_task_title(title):
    """Return True if the title is a non-empty string of at most 100 characters."""
    if not isinstance(title, str) or len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False
    if len(title) > 100:
        print("Error: Task title must be 100 characters or fewer.")
        return False
    return True


def validate_task_description(description):
    """Return True if the description is a non-empty string of at most 500 characters."""
    if not isinstance(description, str) or len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False
    if len(description) > 500:
        print("Error: Task description must be 500 characters or fewer.")
        return False
    return True


def validate_due_date(due_date):
    """Return True if the due date is a valid date in YYYY-MM-DD format."""
    if not isinstance(due_date, str) or len(due_date) != 10:
        print("Error: Due date must be in YYYY-MM-DD format (e.g. 2024-06-26).")
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Error: Due date must be a real date in YYYY-MM-DD format (e.g. 2024-06-26).")
        return False
    return True