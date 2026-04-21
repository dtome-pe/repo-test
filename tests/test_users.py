import pytest


class TestRegister:
    def test_register_success(self, client):
        resp = client.post("/api/v1/users/register", json={
            "username": "charlie",
            "email": "charlie@example.com",
            "password": "strongpass1",
        })
        assert resp.status_code == 201
        body = resp.get_json()
        assert body["username"] == "charlie"
        assert "password_hash" not in body

    def test_register_duplicate_username(self, client):
        payload = {"username": "dave", "email": "dave@example.com", "password": "pass1234"}
        client.post("/api/v1/users/register", json=payload)
        resp = client.post("/api/v1/users/register", json={
            **payload, "email": "dave2@example.com"
        })
        assert resp.status_code == 409

    def test_register_short_password(self, client):
        resp = client.post("/api/v1/users/register", json={
            "username": "eve",
            "email": "eve@example.com",
            "password": "short",
        })
        assert resp.status_code == 400

    def test_register_missing_fields(self, client):
        resp = client.post("/api/v1/users/register", json={"username": "frank"})
        assert resp.status_code == 400


class TestLogin:
    def test_login_success(self, client):
        client.post("/api/v1/users/register", json={
            "username": "grace", "email": "grace@example.com", "password": "mypassword",
        })
        resp = client.post("/api/v1/users/login", json={
            "username": "grace", "password": "mypassword",
        })
        assert resp.status_code == 200
        assert "token" in resp.get_json()

    def test_login_wrong_password(self, client):
        client.post("/api/v1/users/register", json={
            "username": "henry", "email": "henry@example.com", "password": "correct1",
        })
        resp = client.post("/api/v1/users/login", json={
            "username": "henry", "password": "wrong",
        })
        assert resp.status_code == 401

    def test_login_unknown_user(self, client):
        resp = client.post("/api/v1/users/login", json={
            "username": "nobody", "password": "doesntmatter",
        })
        assert resp.status_code == 401

    # no test for /me endpoint yet
