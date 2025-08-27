from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_create_task_default_status():
    resp = client.post("/tasks", json={"title": "Task with default"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["title"] == "Task with default"
    assert data["status"] == "created"


def test_update_task_status():
    resp = client.post("/tasks", json={"title": "Change status"})
    task_id = resp.json()["id"]

    upd = client.put(f"/tasks/{task_id}", json={"status": "done"})
    assert upd.status_code == 200
    assert upd.json()["status"] == "done"


def test_get_nonexistent_task():
    resp = client.get("/tasks/999999")
    assert resp.status_code == 404


def test_update_nonexistent_task():
    resp = client.put("/tasks/999999", json={"title": "ghost"})
    assert resp.status_code == 404


def test_delete_nonexistent_task():
    resp = client.delete("/tasks/999999")
    assert resp.status_code == 404
