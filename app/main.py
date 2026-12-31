import json
import os
import time
from pathlib import Path

import requests
from fastapi import FastAPI, HTTPException, Request
from prometheus_client import Counter, Histogram, make_asgi_app

app = FastAPI(title="capstone-api-B")
REQS = Counter("http_requests_total", "Requetes HTTP", ["method", "path", "status"])
LAT = Histogram("http_request_duration_seconds", "Latence HTTP", ["path"])


@app.middleware("http")
async def metrics_mw(request: Request, call_next):
    t0 = time.time()
    resp = await call_next(request)
    REQS.labels(request.method, request.url.path, str(resp.status_code)).inc()
    LAT.labels(request.url.path).observe(time.time() - t0)
    return resp


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    return {"ready": True}


@app.get("/predict")
def predict(x: float = 0.0):
    return {"input": x, "label": "positive" if x >= 0 else "negative"}


@app.get("/error")
def error():
    raise HTTPException(status_code=500, detail="erreur simulee (TP 9)")


app.mount("/metrics", make_asgi_app())


@app.get("/config")
def config():
    return {"env": os.getenv("APP_ENV", "local")}


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")


@app.post("/ask")
def ask(prompt: str):
    if os.getenv("ASK_BACKEND", "ollama") == "sklearn":
        return ask_sklearn()
    t0 = time.time()
    try:
        r = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
            timeout=120,
        )
        r.raise_for_status()
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail="LLM indisponible") from exc
    data = r.json()
    return {
        "answer": data.get("response", ""),
        "latency_s": round(time.time() - t0, 3),
        "prompt_tokens": data.get("prompt_eval_count", 0),
        "completion_tokens": data.get("eval_count", 0),
    }


def ask_sklearn():
    t0 = time.perf_counter()
    m = json.loads((Path(__file__).parent / "model.json").read_text())
    scores = [
        sum(w * v for w, v in zip(row, m["sample"])) + b
        for row, b in zip(m["coef"], m["intercept"])
    ]
    return {
        "answer": m["classes"][scores.index(max(scores))],
        "latency_s": round(time.perf_counter() - t0, 6),
        "prompt_tokens": 0,
        "completion_tokens": 0,
    }
