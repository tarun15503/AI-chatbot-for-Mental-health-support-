<<<<<<< HEAD
# AI Chatbot for Mental Health Support

A complete Flask + Hugging Face starter project for a supportive mental-health chatbot. It includes a safety-first API, empathetic scripted dialogue, optional DialoGPT fine-tuning, a responsive frontend, and JSONL session logging.

> Important: This app is for emotional support and educational/demo use only. It is not a therapist, clinician, diagnosis tool, or emergency service. If someone may be in immediate danger, they should contact local emergency services or a crisis hotline.

## Features

- Flask API with `/api/chat`, `/api/health`, and `/api/session/<id>`
- Responsive HTML/CSS/JavaScript frontend
- Basic offensive-language and abusive-input filtering
- Crisis/self-harm detection with safe escalation messaging
- Scripted empathetic response layer for anxiety, sadness, stress, loneliness, anger, and sleep issues
- Optional Hugging Face conversational model response layer
- Fine-tuning script for `microsoft/DialoGPT-small`
- Session logs stored as JSONL under `logs/sessions`
- Render and Replit deployment files

## Project Structure

```text
AI_Mental_Health_Chatbot/
  app.py
  chatbot/
    config.py
    dialogues.py
    engine.py
    logger.py
    model.py
    safety.py
  data/
    empathetic_dialogues.jsonl
  logs/
    .gitkeep
  models/
    mental_health_chatbot/
      README.md
  scripts/
    train_model.py
    smoke_test.py
  static/
    css/styles.css
    js/app.js
  templates/
    index.html
  .env.example
  Procfile
  render.yaml
  requirements.txt
```

## Setup

```powershell
cd D:\AI_Mental_Health_Chatbot
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python app.py
```

Open `http://127.0.0.1:5000`.

For a quick API/frontend demo without installing Torch and Transformers first, use:

```powershell
pip install -r requirements-web.txt
python app.py
```

## Train the Model

The app runs without a trained model using safe scripted responses. To fine-tune DialoGPT:

```powershell
python scripts\train_model.py --epochs 3 --model-name microsoft/DialoGPT-small
```

This writes model files into:

```text
models/mental_health_chatbot/
```

Then edit `.env`:

```env
USE_HF_MODEL=true
MODEL_DIR=models/mental_health_chatbot
```

Restart Flask.

## API

### `POST /api/chat`

Request:

```json
{
  "message": "I feel anxious today",
  "session_id": "optional-existing-session-id"
}
```

Response:

```json
{
  "session_id": "uuid",
  "reply": "That sounds heavy...",
  "risk_level": "low",
  "blocked": false,
  "resources": []
}
```

Risk levels are `low`, `medium`, `crisis`, and `blocked`.

## Deployment

### Render

1. Push this project to GitHub.
2. Create a new Render Web Service.
3. Use the included `render.yaml`, or set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
4. Add environment variables from `.env.example`.

For Render, keep `USE_HF_MODEL=false` unless you commit a trained local model or use persistent storage. Large model files can exceed free-tier limits.

### Replit

1. Create a Python Repl.
2. Upload this folder.
3. Install dependencies from `requirements.txt`.
4. Run:

```bash
python app.py
```

## Logging

Each chat request is appended to a daily JSONL file:

```text
logs/sessions/YYYY-MM-DD.jsonl
```

Logged fields include timestamp, session id, message, reply, risk level, flags, and whether the model layer was used.

## Safety Notes

- Crisis language is routed to a direct support response instead of model generation.
- Offensive or abusive messages are blocked with a respectful redirection.
- The generative model is never treated as a clinical authority.
- Avoid storing personally identifying information in production logs.
=======
# AI-chatbot-for-Mental-health-support-
>>>>>>> 07eee419312429a85b08e04ab4aae0229fcf3e98
