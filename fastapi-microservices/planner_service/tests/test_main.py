from fastapi import FastAPI
import pytest

app = FastAPI()

@app.get("/health")
def read_health():
    return {"status": "healthy"}

def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}