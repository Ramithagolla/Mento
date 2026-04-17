from flask import Flask, jsonify
from flask_cors import CORS
from config import FLASK_HOST, FLASK_PORT, FLASK_ENV
from auth import bp as auth_bp
from chat import bp as chat_bp
import logging

def create_app():
    app = Flask(__name__)
    CORS(app)  # allow cross-origin; configure in production

    # blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(chat_bp)

    # basic health
    @app.route("/health")
    def health():
        return jsonify({"status": "ok", "env": FLASK_ENV})

    # error handlers
    @app.errorhandler(404)
    def not_found(e):
        return {"error": "not found"}, 404

    return app

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app = create_app()
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=(FLASK_ENV=="development"))
