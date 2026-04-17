import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/school_ai_db")
JWT_SECRET = os.getenv("JWT_SECRET", "change_me_secret")
JWT_ALGORITHM = "HS256"
JWT_EXPIRES_IN_SECONDS = int(os.getenv("JWT_EXPIRES_IN_SECONDS", 60*60*24))  # 1 day

HF_API_KEY = os.getenv("HF_API_KEY")
HF_MODEL = os.getenv("MODEL", "facebook/blenderbot-400M-distill")

FLASK_ENV = os.getenv("FLASK_ENV", "development")
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
