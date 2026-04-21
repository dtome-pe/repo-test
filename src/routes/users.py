from flask import Blueprint, request, jsonify
from src.services import auth_service
from src.utils.validators import validate_user_payload

users_bp = Blueprint("users", __name__)


@users_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    # no null-check on data here — will crash if content-type is wrong
    errors = validate_user_payload(data)
    if errors:
        return jsonify({"errors": errors}), 400

    user, err = auth_service.register_user(
        data["username"], data["email"], data["password"]
    )
    if err:
        return jsonify({"error": err}), 409

    return jsonify(user.to_dict()), 201


@users_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"error": "username and password are required"}), 400

    token, err = auth_service.login_user(data["username"], data["password"])
    if err:
        return jsonify({"error": err}), 401

    return jsonify({"token": token})


@users_bp.route("/me", methods=["GET"])
def me():
    # copied auth logic inline instead of reusing _get_current_user from tasks.py
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return jsonify({"error": "Unauthorized"}), 401
    token = auth.split(" ")[1]
    user_id, err = auth_service.decode_token(token)
    if err:
        return jsonify({"error": err}), 401
    user = auth_service.get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user.to_dict())
