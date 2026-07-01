import os
import uuid

from flask import Flask, jsonify, render_template, request, session
from flask_cors import CORS

from chatbot.engine import MentalHealthChatbot
from chatbot.logger import SessionLogger


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")
    CORS(app)

    bot = MentalHealthChatbot()
    logger = SessionLogger()

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify(
            {
                "status": "ok",
                "model_enabled": bot.model_enabled,
                "model_ready": bot.model_ready,
            }
        )

    @app.post("/api/chat")
    def chat():
        payload = request.get_json(silent=True) or {}
        message = str(payload.get("message", "")).strip()
        session_id = payload.get("session_id") or session.get("session_id") or str(uuid.uuid4())
        session["session_id"] = session_id

        if not message:
            return (
                jsonify(
                    {
                        "session_id": session_id,
                        "reply": "I am here with you. What would you like to talk about?",
                        "risk_level": "low",
                        "blocked": False,
                        "resources": [],
                    }
                ),
                200,
            )

        result = bot.reply(message, session_id=session_id)
        logger.log_interaction(
            session_id=session_id,
            user_message=message,
            bot_reply=result["reply"],
            risk_level=result["risk_level"],
            flags=result["flags"],
            model_used=result["model_used"],
        )

        return jsonify({"session_id": session_id, **result})

    @app.get("/api/session/<session_id>")
    def session_log(session_id: str):
        return jsonify(logger.get_session(session_id))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=os.getenv("FLASK_DEBUG") == "1")
