from src.db.connection import db
from src.models.task import Task, VALID_STATUSES, VALID_PRIORITIES


def get_all_tasks(owner_id, status=None, priority=None):
    """Return all tasks for a given owner, with optional filters."""
    query = Task.query.filter_by(owner_id=owner_id)

    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)

    # TODO: add sorting, pagination
    return query.all()


def get_task(task_id, owner_id):
    return Task.query.filter_by(id=task_id, owner_id=owner_id).first()


def create_task(owner_id, data):
    """
    Create a new task.

    Args:
        owner_id: ID of the task owner.
        data: dict with task fields.

    Returns:
        The created Task instance.
    """
    task = Task(
        title=data["title"],
        description=data.get("description", ""),
        status=data.get("status", "todo"),
        priority=data.get("priority", "medium"),
        due_date=data.get("due_date"),
        owner_id=owner_id,
    )
    db.session.add(task)
    db.session.commit()
    return task


def update_task(task, data):
    if "title" in data:
        task.title = data["title"]
    if "description" in data:
        task.description = data["description"]
    if "status" in data:
        task.status = data["status"]
    if "priority" in data:
        task.priority = data["priority"]
    if "due_date" in data:
        task.due_date = data["due_date"]

    db.session.commit()
    return task


def delete_task(task):
    db.session.delete(task)
    db.session.commit()
