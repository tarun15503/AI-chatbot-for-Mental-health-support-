import random


INTENT_KEYWORDS = {
    "greeting": {"hello", "hi", "hey", "good morning", "good evening"},
    "anxiety": {"anxious", "anxiety", "panic", "nervous", "worried", "fear"},
    "sadness": {"sad", "depressed", "cry", "low", "empty", "hopeless"},
    "stress": {"stress", "overwhelmed", "pressure", "burnout", "exam", "workload"},
    "loneliness": {"alone", "lonely", "isolated", "ignored", "no one"},
    "anger": {"angry", "mad", "furious", "irritated", "annoyed"},
    "sleep": {"sleep", "insomnia", "tired", "exhausted", "nightmare"},
}

RESPONSES = {
    "greeting": [
        "Hi, I am here with you. What has your day been like?",
        "Hey. Take a breath with me for a moment. What would you like to talk through?",
    ],
    "anxiety": [
        "Anxiety can make everything feel urgent at once. Try naming three things you can see, two sounds you can hear, and one thing your body is touching right now. What is the strongest worry in the room?",
        "That sounds really unsettling. Let us slow it down: what happened just before the anxiety started rising?",
    ],
    "sadness": [
        "I am sorry today feels this heavy. You do not have to package it neatly here. What part of the sadness feels loudest right now?",
        "That sounds painful. I am listening. Has this feeling been building for a while, or did something specific trigger it?",
    ],
    "stress": [
        "That is a lot of pressure to carry. Let us separate what is urgent from what is important. What is one thing that truly needs attention first?",
        "Overwhelm often blurs everything together. If we could make the next ten minutes gentler, what small task or pause would help most?",
    ],
    "loneliness": [
        "Feeling alone can hurt in a very quiet way. I am here with you right now. Is there one person you could safely message, even with something simple like 'Can you talk for a minute?'",
        "That sounds isolating. You deserve connection, not just endurance. When do you feel the loneliness most strongly?",
    ],
    "anger": [
        "Anger usually carries a message about hurt, fear, or a boundary. What do you think your anger is trying to protect?",
        "It makes sense that your body is reacting strongly. Before deciding what to do, can we give the feeling a name and a place to land?",
    ],
    "sleep": [
        "Poor sleep can make emotions feel sharper. Tonight, it may help to lower the goal from 'sleep perfectly' to 'rest my body.' What usually keeps your mind awake?",
        "Exhaustion makes everything harder. If you can, dim the lights, put the phone a little farther away, and let your breathing get slower. What has sleep been like lately?",
    ],
    "default": [
        "I hear you. That sounds like something worth taking seriously. Can you tell me a little more about what happened?",
        "Thank you for saying that here. What would feel most helpful right now: being heard, calming down, or thinking through next steps?",
        "That sounds difficult. Let us take it one piece at a time. What is the main feeling you notice in your body right now?",
    ],
}


def detect_intent(text: str) -> str:
    normalized = text.lower()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            return intent
    return "default"


def scripted_response(text: str) -> tuple[str, str]:
    intent = detect_intent(text)
    return random.choice(RESPONSES[intent]), intent
