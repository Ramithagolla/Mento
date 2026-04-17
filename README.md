1. Copy .env.example -> .env and fill values.
2. pip install -r requirements.txt
3. python src/app.py
4. API endpoints:
   - POST /api/auth/register (student/teacher)
   - POST /api/auth/login
   - POST /api/chat (protected) -> { "message": "...", "context": {...} }
