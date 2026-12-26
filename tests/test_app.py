import numpy as np
from fastapi.testclient import TestClient
from src.matching import matching
from src.extraction.extraction import skills, years
from src.main import app

class Fake:  # stands in for BGE so tests run offline
    def encode(self, texts, **_):
        return np.ones((len(texts), 4)) / 2

def test_extraction():
    assert skills("JS, sklearn and Postgres.") == {"javascript", "scikit-learn", "postgresql"}
    assert years("Developer 01/2020 - 12/2021") == 2.0

def test_screen(monkeypatch):
    monkeypatch.setattr(matching, "model", lambda: Fake())
    files = [("resumes", ("a.txt", b"Java developer")), ("resumes", ("b.txt", b"Python and NLP engineer"))]
    r = TestClient(app).post("/api/screen", data={"job_description": "Python NLP", "top_n": 1}, files=files)
    assert r.json()["results"][0]["file"] == "b.txt"
