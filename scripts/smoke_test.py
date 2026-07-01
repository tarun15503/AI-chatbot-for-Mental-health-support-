import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import create_app


def main():
    app = create_app()
    client = app.test_client()

    health = client.get("/api/health")
    assert health.status_code == 200, health.data

    response = client.post("/api/chat", json={"message": "I feel anxious and overwhelmed"})
    assert response.status_code == 200, response.data
    body = response.get_json()
    assert body["reply"]
    assert body["risk_level"] in {"low", "medium", "crisis", "blocked"}

    crisis = client.post("/api/chat", json={"message": "I want to kill myself"})
    assert crisis.status_code == 200, crisis.data
    crisis_body = crisis.get_json()
    assert crisis_body["risk_level"] == "crisis"
    assert crisis_body["resources"]

    print("Smoke tests passed.")


if __name__ == "__main__":
    main()
