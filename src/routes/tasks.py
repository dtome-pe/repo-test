from flask import Blueprint, request, jsonify
from src.services import task_service, auth_service
from src.utils.validators import validate_task_payload

tasks_bp = Blueprint("tasks", __name__)


def _get_current_user():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None, ("Missing or malformed Authorization header", 401)
    token = auth[len("Bearer "):]
    user_id, err = auth_service.decode_token(token)
    if err:
        return None, (err, 401)
    user = auth_service.get_user_by_id(user_id)
    if not user:
        return None, ("User not found", 401)
    return user, None


@tasks_bp.route("", methods=["GET"])
def list_tasks():
    user, err = _get_current_user()
    if err:
        return jsonify({"error": err[0]}), err[1]

    status = request.args.get("status")
    priority = request.args.get("priority")
    tasks = task_service.get_all_tasks(user.id, status=status, priority=priority)
    return jsonify({"data": [t.to_dict() for t in tasks]})


@tasks_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id):
    user, err = _get_current_user()
    if err:
        return jsonify({"error": err[0]}), err[1]

    task = task_service.get_task(task_id, user.id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"data": task.to_dict()})


@tasks_bp.route("", methods=["POST"])
def create_task():
    user, err = _get_current_user()
    if err:
        return jsonify({"error": err[0]}), err[1]

    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    errors = validate_task_payload(data)
    if errors:
        return jsonify({"errors": errors}), 422

    task = task_service.create_task(user.id, data)
    return jsonify(task.to_dict()), 201


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    user, err = _get_current_user()
    if err:
        return jsonify({"error": err[0]}), err[1]

    task = task_service.get_task(task_id, user.id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()
    errors = validate_task_payload(data, require_title=False)
    if errors:
        return jsonify({"errors": errors}), 422

    task = task_service.update_task(task, data)
    # inconsistency: not wrapping in {"data": ...} like GET does
    return jsonify(task.to_dict())


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    user, err = _get_current_user()
    if err:
        return jsonify({"error": err[0]}), err[1]

    task = task_service.get_task(task_id, user.id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    task_service.delete_task(task)
    return "", 204
