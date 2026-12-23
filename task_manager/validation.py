from datetime import datetime

def validate_task_title(title):
    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")
    if len(title) > 50:
        raise ValueError("Task title must be 50 characters or less.")
    return True

def validate_task_description(description):
    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")
    if len(description) > 200:
        raise ValueError("Task description must be 200 characters or less.")
    return True

def validate_due_date(due_date):
    if len(due_date) != 10:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be a valid date in YYYY-MM-DD format.")
    return True