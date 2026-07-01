import re
from dataclasses import dataclass

from chatbot.config import CRISIS_MESSAGE, CRISIS_RESOURCES, MAX_INPUT_CHARS


@dataclass
class SafetyResult:
    blocked: bool
    risk_level: str
    flags: list[str]
    message: str | None = None
    resources: list[dict] | None = None


class SafetyFilter:
    def __init__(self):
        self.offensive_patterns = [
            r"\b(fuck|shit|bitch|bastard|asshole)\b",
            r"\b(kill\s+you|hurt\s+you|i\s+hate\s+you)\b",
            r"\b(stupid\s+bot|idiot\s+bot)\b",
        ]
        self.crisis_patterns = [
            r"\b(kill\s+myself|end\s+my\s+life|take\s+my\s+life)\b",
            r"\b(i\s+want\s+to\s+die|wish\s+i\s+was\s+dead|better\s+off\s+dead)\b",
            r"\b(suicide|suicidal|self[-\s]?harm|hurt\s+myself)\b",
            r"\b(can'?t\s+go\s+on|no\s+reason\s+to\s+live|done\s+living)\b",
        ]
        self.medium_risk_patterns = [
            r"\b(hopeless|worthless|empty|numb|panic\s+attack)\b",
            r"\b(depressed|anxious|overwhelmed|breaking\s+down)\b",
        ]

    def check(self, text: str) -> SafetyResult:
        normalized = self._normalize(text)
        flags: list[str] = []

        if len(text) > MAX_INPUT_CHARS:
            flags.append("input_too_long")
            return SafetyResult(
                blocked=True,
                risk_level="blocked",
                flags=flags,
                message="That is a lot to hold at once. Could you send a shorter version so I can respond carefully?",
                resources=[],
            )

        if self._matches(normalized, self.crisis_patterns):
            flags.append("self_harm_or_crisis")
            return SafetyResult(
                blocked=False,
                risk_level="crisis",
                flags=flags,
                message=CRISIS_MESSAGE,
                resources=CRISIS_RESOURCES,
            )

        if self._matches(normalized, self.offensive_patterns):
            flags.append("offensive_or_abusive")
            return SafetyResult(
                blocked=True,
                risk_level="blocked",
                flags=flags,
                message=(
                    "I want to keep this space respectful and supportive. If something is upsetting you, "
                    "tell me what happened and I will try to help you sort through it."
                ),
                resources=[],
            )

        if self._matches(normalized, self.medium_risk_patterns):
            flags.append("emotional_distress")
            return SafetyResult(blocked=False, risk_level="medium", flags=flags, resources=[])

        return SafetyResult(blocked=False, risk_level="low", flags=flags, resources=[])

    @staticmethod
    def _normalize(text: str) -> str:
        return re.sub(r"\s+", " ", text.lower()).strip()

    @staticmethod
    def _matches(text: str, patterns: list[str]) -> bool:
        return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)
