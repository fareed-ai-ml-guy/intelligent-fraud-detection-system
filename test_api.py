import json
from pathlib import Path

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)
EXAMPLES = json.loads((Path(__file__).parents[1] / "artifacts" / "examples.json").read_text())


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_predict_valid():
    for ex in EXAMPLES:
        r = client.post("/predict", json=ex)
        assert r.status_code == 200
        assert 0 <= r.json()["fraud_probability"] <= 1
        assert r.json()["decision"] in {"approve", "review", "block"}


def test_minimal_request():
    body = {"TransactionDT": 100000, "TransactionAmt": 50, "ProductCD": "W", "card1": 1234}
    assert client.post("/predict", json=body).status_code == 200


def test_rejects_negative_amount():
    assert client.post("/predict", json={**EXAMPLES[0], "TransactionAmt": -1}).status_code == 422


def test_rejects_unknown_field():
    assert client.post("/predict", json={**EXAMPLES[0], "hack": 1}).status_code == 422


def test_deterministic():
    a, b = (client.post("/predict", json=EXAMPLES[0]).json() for _ in range(2))
    assert a == b