from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_todo():
    response = client.post(
        "/todos/",
        json={"title": "Test Todo", "description": "Test Description"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["is_completed"] is False


def test_get_todos():
    response = client.get("/todos/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_todo():
    create = client.post("/todos/", json={"title": "Update Test"})
    todo_id = create.json()["id"]

    response = client.put(
        f"/todos/{todo_id}",
        json={"is_completed": True}
    )
    assert response.status_code == 200
    assert response.json()["is_completed"] is True


def test_delete_todo():
    create = client.post("/todos/", json={"title": "Delete Test"})
    todo_id = create.json()["id"]

    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 204
