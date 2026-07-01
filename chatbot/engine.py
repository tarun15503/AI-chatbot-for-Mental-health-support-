from collections import defaultdict, deque

from chatbot.config import MAX_HISTORY_TURNS
from chatbot.dialogues import scripted_response
from chatbot.model import HuggingFaceResponder
from chatbot.safety import SafetyFilter


class MentalHealthChatbot:
    def __init__(self):
        self.safety = SafetyFilter()
        self.model = HuggingFaceResponder()
        self.history = defaultdict(lambda: deque(maxlen=MAX_HISTORY_TURNS))

    @property
    def model_enabled(self) -> bool:
        return self.model.enabled

    @property
    def model_ready(self) -> bool:
        return self.model.ready

    def reply(self, user_message: str, session_id: str) -> dict:
        safety = self.safety.check(user_message)

        if safety.risk_level == "crisis":
            self._remember(session_id, user_message, safety.message or "")
            return {
                "reply": safety.message,
                "risk_level": safety.risk_level,
                "blocked": False,
                "flags": safety.flags,
                "resources": safety.resources or [],
                "model_used": False,
            }

        if safety.blocked:
            return {
                "reply": safety.message,
                "risk_level": safety.risk_level,
                "blocked": True,
                "flags": safety.flags,
                "resources": safety.resources or [],
                "model_used": False,
            }

        base_reply, intent = scripted_response(user_message)
        model_reply = self.model.generate(user_message)
        model_used = bool(model_reply)

        if model_reply:
            reply = f"{base_reply}\n\nOne gentle next step: {model_reply}"
        else:
            reply = base_reply

        self._remember(session_id, user_message, reply)

        return {
            "reply": reply,
            "risk_level": safety.risk_level,
            "blocked": False,
            "flags": [*safety.flags, f"intent:{intent}"],
            "resources": safety.resources or [],
            "model_used": model_used,
        }

    def _remember(self, session_id: str, user_message: str, bot_reply: str):
        self.history[session_id].append({"user": user_message, "bot": bot_reply})
