from passlib.hash import bcrypt
from db import users
from bson.objectid import ObjectId


def hash_password(password: str) -> str:
    """Hash a plain password using bcrypt."""
    return bcrypt.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """Verify password against the hashed version."""
    return bcrypt.verify(password, hashed)


def create_user(name: str, email: str, role: str, password: str, extra: dict = None):
    """Create and store a new user document."""
    doc = {
        "name": name,
        "email": email.lower(),
        "role": role,
        "password": hash_password(password),
        "extra": extra or {},
    }

    result = users.insert_one(doc)
    doc["_id"] = result.inserted_id  # ensure _id is included in returned doc
    return doc


def find_user_by_email(email: str):
    """Find user by email."""
    return users.find_one({"email": email.lower()})


def find_user_by_id(user_id: str):
    """Find user by MongoDB _id string safely."""
    try:
        return users.find_one({"_id": ObjectId(user_id)})
    except Exception:
        return None
