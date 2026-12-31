from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_predict():
    assert client.get("/predict?x=1").json()["label"] == "positive"


def test_ask(monkeypatch):
    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"response": "salut", "prompt_eval_count": 3, "eval_count": 2}

    monkeypatch.setattr("app.main.requests.post", lambda *a, **k: FakeResponse())
    body = client.post("/ask?prompt=bonjour").json()
    assert body["answer"] == "salut"
    assert body["completion_tokens"] == 2


def test_ask_sklearn(monkeypatch):
    monkeypatch.setenv("ASK_BACKEND", "sklearn")
    body = client.post("/ask?prompt=bonjour").json()
    assert body["answer"] in {"setosa", "versicolor", "virginica"}
