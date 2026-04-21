from src.models.task import VALID_STATUSES, VALID_PRIORITIES


def validate_task_payload(data, require_title=True):
    """Validate task creation/update payload. Returns list of error strings."""
    errors = []

    if require_title and not data.get("title"):
        errors.append("title is required")
    elif "title" in data and len(data["title"]) > 200:
        errors.append("title must be 200 characters or fewer")

    if "status" in data and data["status"] not in VALID_STATUSES:
        errors.append(f"status must be one of: {', '.join(VALID_STATUSES)}")

    if "priority" in data and data["priority"] not in VALID_PRIORITIES:
        errors.append(f"priority must be one of: {', '.join(VALID_PRIORITIES)}")

    # TODO: validate due_date format

    return errors


def validate_user_payload(data):
    errors = []
    if not data.get("username"):
        errors.append("username is required")
    if not data.get("email"):
        errors.append("email is required")
    # no email format check yet
    if not data.get("password"):
        errors.append("password is required")
    elif len(data["password"]) < 8:
        errors.append("password must be at least 8 characters")
    return errors
