import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"CI/CD Lab 7" in r.data

def test_submit_success(client):
    r = client.post("/submit", json={"name": "Alice"})
    assert r.status_code == 200
    assert r.get_json()["message"] == "Hello, Alice!"

def test_submit_empty(client):
    r = client.post("/submit", json={"name": ""})
    assert r.status_code == 400
    assert "error" in r.get_json()