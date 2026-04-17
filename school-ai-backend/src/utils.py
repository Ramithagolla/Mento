import time
import jwt
from config import JWT_SECRET, JWT_ALGORITHM, JWT_EXPIRES_IN_SECONDS


def create_jwt_token(user_id: str, role: str) -> str:
    """
    Generate a JWT token containing user ID and role.
    """
    payload = {
        "sub": str(user_id),
        "role": role,
        "iat": int(time.time()),
        "exp": int(time.time()) + JWT_EXPIRES_IN_SECONDS,
    }

    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    # In PyJWT >=2.0, jwt.encode already returns a string
    return token


def decode_jwt(token: str):
    """
    Safely decode a JWT token.
    Returns:
        dict  -> decoded payload
        None  -> invalid / expired / empty token
    """
    if not token or not isinstance(token, str):
        return None

    try:
        decoded = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return decoded

    except jwt.ExpiredSignatureError:
        # Token is expired
        return None

    except jwt.InvalidTokenError:
        # Signature incorrect, malformed token, etc.
        return None

    except Exception:
        # Any unexpected error
        return None
