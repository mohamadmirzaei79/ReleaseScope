"""ReleaseScope HTTP API and dashboard."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from comparison import Comparison
from build_demo import build

app = FastAPI(title="ReleaseScope", version="1.0.0")
root = Path(__file__).parent


@app.post("/api/compare")
def compare_release(payload: Comparison):
    return payload.report()


@app.get("/demo.json")
def demo():
    return build()


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(root / "index.html")
