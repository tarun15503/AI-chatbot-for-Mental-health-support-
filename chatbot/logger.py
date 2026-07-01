import json
from datetime import datetime, timezone

from chatbot.config import LOG_DIR


class SessionLogger:
    def __init__(self):
        LOG_DIR.mkdir(parents=True, exist_ok=True)

    def log_interaction(
        self,
        session_id: str,
        user_message: str,
        bot_reply: str,
        risk_level: str,
        flags: list[str],
        model_used: bool,
    ):
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "session_id": session_id,
            "user_message": user_message,
            "bot_reply": bot_reply,
            "risk_level": risk_level,
            "flags": flags,
            "model_used": model_used,
        }
        log_file = LOG_DIR / f"{datetime.now(timezone.utc).date().isoformat()}.jsonl"
        with log_file.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    def get_session(self, session_id: str) -> dict:
        interactions = []
        for log_file in sorted(LOG_DIR.glob("*.jsonl")):
            with log_file.open("r", encoding="utf-8") as handle:
                for line in handle:
                    if not line.strip():
                        continue
                    record = json.loads(line)
                    if record.get("session_id") == session_id:
                        interactions.append(record)
        return {"session_id": session_id, "interactions": interactions}
