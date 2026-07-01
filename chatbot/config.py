import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs" / "sessions"
MODEL_DIR = Path(os.getenv("MODEL_DIR", BASE_DIR / "models" / "mental_health_chatbot"))
FALLBACK_MODEL_NAME = os.getenv("FALLBACK_MODEL_NAME", "microsoft/DialoGPT-small")

USE_HF_MODEL = os.getenv("USE_HF_MODEL", "false").lower() in {"1", "true", "yes"}
MAX_INPUT_CHARS = int(os.getenv("MAX_INPUT_CHARS", "700"))
MAX_HISTORY_TURNS = int(os.getenv("MAX_HISTORY_TURNS", "6"))

CRISIS_RESOURCES = [
    {
        "label": "United States and Canada: call or text 988",
        "url": "https://988lifeline.org/",
    },
    {
        "label": "United Kingdom and ROI: Samaritans 116 123",
        "url": "https://www.samaritans.org/how-we-can-help/contact-samaritan/",
    },
    {
        "label": "India: Tele-MANAS 14416 or 1-800-891-4416",
        "url": "https://telemanas.mohfw.gov.in/",
    },
    {
        "label": "Find local crisis lines worldwide",
        "url": "https://findahelpline.com/",
    },
]

CRISIS_MESSAGE = (
    "I am really sorry you are feeling this much pain. Your safety matters more than this chat. "
    "If you might hurt yourself or you are in immediate danger, please call your local emergency "
    "number now, or contact a crisis line. If you can, move away from anything you could use to "
    "harm yourself and reach out to a trusted person nearby. I can stay with you here, but I cannot "
    "provide emergency help."
)
