from flask import Blueprint, request, jsonify
from models import create_user, find_user_by_email, verify_password
from utils import create_jwt_token

bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@bp.route("/register", methods=["POST"])
def register():
    """
    Register a new user.
    Expected JSON:
    {
        "name": "Ramitha",
        "email": "ramitha@example.com",
        "password": "secret",
        "role": "student" or "teacher",
        "extra": {...}  # optional metadata
    }
    """
    data = request.get_json() or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "student")
    extra = data.get("extra", {})

    # Validate fields
    if not (name and email and password and role):
        return jsonify({"error": "name, email, password, role are required"}), 400

    # Check if email already exists
    if find_user_by_email(email):
        return jsonify({"error": "user already exists"}), 400

    # Create user
    new_user = create_user(
        name=name,
        email=email,
        role=role,
        password=password,
        extra=extra
    )

    user_id = str(new_user["_id"])

    # Create token
    token = create_jwt_token(user_id, role)

    return jsonify({
        "message": "registered successfully",
        "user_id": user_id,
        "token": token
    }), 201


@bp.route("/login", methods=["POST"])
def login():
    """
    Login endpoint.
    Expected JSON:
    {
        "email": "...",
        "password": "..."
    }
    Returns JWT token + user details.
    """
    data = request.get_json() or {}

    email = (data.get("email") or "").lower()
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password required"}), 400

    # Find user
    user = find_user_by_email(email)
    if not user:
        return jsonify({"error": "user not found"}), 404

    # Validate password
    if not verify_password(password, user["password"]):
        return jsonify({"error": "invalid credentials"}), 401

    # Generate token
    token = create_jwt_token(str(user["_id"]), user.get("role", "student"))

    # Response user object
    user_out = {
        "id": str(user["_id"]),
        "name": user.get("name"),
        "email": user.get("email"),
        "role": user.get("role"),
        "extra": user.get("extra", {})
    }

    return jsonify({
        "message": "login successful",
        "token": token,
        "user": user_out
    }), 200
