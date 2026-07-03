"""Smoke tests for the StreakUp API reference build.

These lock the reference to the behavior the lessons promise (201 / 200 / 422), so
CI catches any drift when dependencies change. Run from the api/ folder: `pytest`.
"""
from fastapi.testclient import TestClient

from main import app, habits

client = TestClient(app)


def setup_function():
    # Reset the in-memory store between tests.
    habits.clear()


def test_create_returns_201_and_habitout_shape():
    r = client.post("/habits", json={"name": "Drink water"})
    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "name": "Drink water",
        "current_streak": 0,
        "done_today": False,
    }


def test_created_habit_appears_in_list():
    client.post("/habits", json={"name": "Read"})
    r = client.get("/habits")
    assert r.status_code == 200
    assert r.json() == [
        {"id": 1, "name": "Read", "current_streak": 0, "done_today": False}
    ]


def test_empty_list_is_200_and_empty():
    r = client.get("/habits")
    assert r.status_code == 200
    assert r.json() == []


def test_missing_name_is_422_not_500():
    r = client.post("/habits", json={})
    assert r.status_code == 422
    # The body's `detail` names the missing field (exact wording varies by version).
    assert r.json()["detail"][0]["loc"] == ["body", "name"]
