from pymongo import MongoClient
from config import MONGODB_URI

# Connect to MongoDB safely
try:
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    # Forces a ping to confirm connection
    client.admin.command("ping")
except Exception as e:
    raise RuntimeError(f"MongoDB connection error: {e}")

# Get database from URI or fallback
db = client.get_default_database()
if db is None:
    # URI did NOT include a DB name → fallback DB
    db = client["school_ai_db"]

# Collections
users = db["users"]                 # User accounts
student_queries = db["student_queries"]  # Chat queries
sessions = db["sessions"]           # Optional session storage
