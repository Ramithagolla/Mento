from flask import Blueprint, request, jsonify, current_app
from utils import decode_jwt
from hf_client import chat_with_model
from db import student_queries
from bson.objectid import ObjectId
import datetime

bp = Blueprint("chat", __name__, url_prefix="/api")


def require_auth(request):
    """Extract and validate JWT token from Authorization header."""
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None

    token = auth.split(" ", 1)[1].strip()
    decoded = decode_jwt(token)
    return decoded


@bp.route("/chat", methods=["POST"])
def chat():
    """
    Protected chat endpoint.

    Expected JSON:
    {
        "message": "Hello AI",
        "metadata": { ... optional ... }
    }
    """
    decoded = require_auth(request)
    if not decoded:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    msg = data.get("message", "").strip()

    if not msg:
        return jsonify({"error": "message required"}), 400

    user_id = decoded.get("sub")
    metadata = data.get("metadata", {})

    # Call HuggingFace model
    try:
        response_text = chat_with_model(msg)
    except Exception as e:
        current_app.logger.exception("HuggingFace API error")
        return jsonify({"error": "Model error", "details": str(e)}), 500

    # Prepare DB document safely
    try:
        db_doc = {
            "user_id": ObjectId(user_id) if user_id else None,
            "message": msg,
            "response": response_text,
            "metadata": metadata,
            "timestamp": datetime.datetime.utcnow()
        }
    except Exception:
        return jsonify({"error": "Invalid user ID format"}), 400

    # Save chat to MongoDB
    try:
        student_queries.insert_one(db_doc)
    except Exception as e:
        current_app.logger.exception("MongoDB Insert Error")
        return jsonify({"error": "database error", "details": str(e)}), 500

    return jsonify({
        "message": msg,
        "response": response_text,
        "ok": True
    }), 200
