import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Hello DevOps!",
        "status": "success"
    }


def test_hello():
    response = client.get("/hello/Sandeep")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Hello Sandeep!",
        "status": "success"
    }


def test_hello_different_name():
    response = client.get("/hello/Rahul")

    assert response.status_code == 200
    assert response.json()["message"] == "Hello Rahul!"
