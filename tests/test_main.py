import pytest
from fastapi.testclient import TestClient

from app.main import app, tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_tasks():
    tasks.clear()


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Сервер FastAPI работает"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_task():
    response = client.post("/tasks", json={"title": "Изучить Git"})
    assert response.status_code == 201
    task = response.json()
    assert task == {"id": 1, "title": "Изучить Git", "done": False}
    assert client.get("/tasks/1").json() == task


def test_list_tasks():
    client.post("/tasks", json={"title": "Первая"})
    client.post("/tasks", json={"title": "Вторая", "done": True})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_delete_task():
    client.post("/tasks", json={"title": "Удалить"})
    assert client.delete("/tasks/1").status_code == 204
    assert client.get("/tasks/1").status_code == 404


def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Задача не найдена"


def test_create_task_validation_error():
    response = client.post("/tasks", json={"done": True})
    assert response.status_code == 422
