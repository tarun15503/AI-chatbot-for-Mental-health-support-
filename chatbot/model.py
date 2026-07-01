from __future__ import annotations

from pathlib import Path

from chatbot.config import FALLBACK_MODEL_NAME, MODEL_DIR, USE_HF_MODEL


class HuggingFaceResponder:
    def __init__(self):
        self.enabled = USE_HF_MODEL
        self.ready = False
        self.tokenizer = None
        self.model = None

        if self.enabled:
            self._load()

    def _load(self):
        try:
            from transformers import AutoModelForCausalLM, AutoTokenizer
        except ImportError:
            self.enabled = False
            return

        model_source = str(MODEL_DIR) if Path(MODEL_DIR).exists() and any(Path(MODEL_DIR).iterdir()) else FALLBACK_MODEL_NAME
        self.tokenizer = AutoTokenizer.from_pretrained(model_source)
        self.model = AutoModelForCausalLM.from_pretrained(model_source)

        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token

        self.ready = True

    def generate(self, user_message: str) -> str | None:
        if not self.enabled or not self.ready:
            return None

        prompt = (
            "You are a warm, brief, non-clinical emotional support chatbot. "
            "Do not diagnose, prescribe, or claim to be a therapist. "
            f"User: {user_message}\nSupportive reply:"
        )

        encoded = self.tokenizer.encode(prompt + self.tokenizer.eos_token, return_tensors="pt", truncation=True, max_length=512)
        output = self.model.generate(
            encoded,
            max_new_tokens=70,
            do_sample=True,
            temperature=0.75,
            top_p=0.92,
            pad_token_id=self.tokenizer.eos_token_id,
        )
        decoded = self.tokenizer.decode(output[:, encoded.shape[-1] :][0], skip_special_tokens=True).strip()
        return self._clean(decoded)

    @staticmethod
    def _clean(text: str) -> str | None:
        if not text:
            return None
        text = " ".join(text.split())
        if len(text) < 12 or len(text) > 500:
            return None
        unsafe_phrases = ["as a therapist", "you should die", "diagnosis is", "take medication"]
        if any(phrase in text.lower() for phrase in unsafe_phrases):
            return None
        return text
