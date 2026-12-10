import sys

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / "todos.db"
    monkeypatch.setenv("DB_PATH", str(db_path))
    sys.modules.pop("app", None)
    import app

    return TestClient(app.app)


def test_create_todo(client):
    response = client.post(
        "/todos/", json={"title": "Buy milk", "description": "From the store"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Buy milk"
    assert data["description"] == "From the store"
    assert data["completed"] is False


def test_create_todo_defaults(client):
    response = client.post("/todos/", json={"title": "Read book"})
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == ""
    assert data["completed"] is False


def test_list_todos_empty(client):
    response = client.get("/todos/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_todos(client):
    client.post("/todos/", json={"title": "One"})
    client.post("/todos/", json={"title": "Two"})
    response = client.get("/todos/")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_todo(client):
    client.post("/todos/", json={"title": "First"})
    response = client.get("/todos/1")
    assert response.status_code == 200
    assert response.json()["title"] == "First"


def test_get_todo_not_found(client):
    response = client.get("/todos/999")
    assert response.status_code == 404


def test_update_todo(client):
    client.post("/todos/", json={"title": "Old", "completed": False})
    response = client.put("/todos/1", json={"title": "New", "completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New"
    assert data["completed"] is True


def test_update_todo_partial(client):
    client.post("/todos/", json={"title": "Old", "description": "Desc"})
    response = client.put("/todos/1", json={"completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Old"
    assert data["description"] == "Desc"
    assert data["completed"] is True


def test_update_todo_not_found(client):
    response = client.put("/todos/999", json={"title": "X"})
    assert response.status_code == 404


def test_delete_todo(client):
    client.post("/todos/", json={"title": "To delete"})
    response = client.delete("/todos/1")
    assert response.status_code == 204
    response = client.get("/todos/1")
    assert response.status_code == 404


def test_delete_todo_not_found(client):
    response = client.delete("/todos/999")
    assert response.status_code == 404


def test_database_is_fresh_per_test(client):
    response = client.get("/todos/")
    assert response.json() == []


def test_root_returns_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "<html" in response.text.lower()
    assert "Todo" in response.text


def test_toggle_todo_false_to_true(client):
    client.post("/todos/", json={"title": "One", "completed": False})
    response = client.patch("/todos/1/toggle")
    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_toggle_todo_true_to_false(client):
    client.post("/todos/", json={"title": "Two", "completed": True})
    response = client.patch("/todos/1/toggle")
    assert response.status_code == 200
    assert response.json()["completed"] is False


def test_toggle_todo_not_found(client):
    response = client.patch("/todos/999/toggle")
    assert response.status_code == 404
