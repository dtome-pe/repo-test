import pytest
from tests.conftest import register_and_login


def auth_headers(token):
    return {"Authorization": f"Bearer {token}"}


class TestCreateTask:
    def test_create_basic(self, client):
        token = register_and_login(client)
        resp = client.post("/api/v1/tasks", json={"title": "Buy milk"},
                           headers=auth_headers(token))
        assert resp.status_code == 201
        data = resp.get_json()
        assert data["title"] == "Buy milk"
        assert data["status"] == "todo"

    def test_create_requires_title(self, client):
        token = register_and_login(client)
        resp = client.post("/api/v1/tasks", json={"description": "oops"},
                           headers=auth_headers(token))
        assert resp.status_code == 422

    def test_create_invalid_status(self, client):
        token = register_and_login(client)
        resp = client.post("/api/v1/tasks",
                           json={"title": "Task", "status": "flying"},
                           headers=auth_headers(token))
        assert resp.status_code == 422

    def test_create_without_auth(self, client):
        resp = client.post("/api/v1/tasks", json={"title": "Secret task"})
        assert resp.status_code == 401


class TestGetTask:
    def test_get_own_task(self, client):
        token = register_and_login(client)
        create_resp = client.post("/api/v1/tasks", json={"title": "My task"},
                                  headers=auth_headers(token))
        task_id = create_resp.get_json()["id"]

        resp = client.get(f"/api/v1/tasks/{task_id}", headers=auth_headers(token))
        assert resp.status_code == 200
        assert resp.get_json()["data"]["title"] == "My task"

    def test_cannot_get_other_users_task(self, client):
        token_a = register_and_login(client, username="alice")
        token_b = register_and_login(client, username="bob")

        create_resp = client.post("/api/v1/tasks", json={"title": "Alice's task"},
                                  headers=auth_headers(token_a))
        task_id = create_resp.get_json()["id"]

        resp = client.get(f"/api/v1/tasks/{task_id}", headers=auth_headers(token_b))
        assert resp.status_code == 404

    def test_get_nonexistent(self, client):
        token = register_and_login(client)
        resp = client.get("/api/v1/tasks/9999", headers=auth_headers(token))
        assert resp.status_code == 404


class TestUpdateTask:
    def test_update_status(self, client):
        token = register_and_login(client)
        task_id = client.post("/api/v1/tasks", json={"title": "T"},
                              headers=auth_headers(token)).get_json()["id"]

        resp = client.put(f"/api/v1/tasks/{task_id}",
                          json={"status": "in_progress"},
                          headers=auth_headers(token))
        assert resp.status_code == 200
        assert resp.get_json()["status"] == "in_progress"

    # TODO: test partial updates, test due_date parsing


class TestDeleteTask:
    def test_delete_own_task(self, client):
        token = register_and_login(client)
        task_id = client.post("/api/v1/tasks", json={"title": "Gone"},
                              headers=auth_headers(token)).get_json()["id"]

        resp = client.delete(f"/api/v1/tasks/{task_id}", headers=auth_headers(token))
        assert resp.status_code == 204

        get_resp = client.get(f"/api/v1/tasks/{task_id}", headers=auth_headers(token))
        assert get_resp.status_code == 404
