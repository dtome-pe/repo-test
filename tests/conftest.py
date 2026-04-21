import pytest
from src.app import create_app
from src.db.connection import db as _db, reset_db
from config import TestConfig


@pytest.fixture(scope="session")
def app():
    app = create_app(TestConfig)
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()


@pytest.fixture(scope="function")
def client(app):
    return app.test_client()


@pytest.fixture(scope="function", autouse=True)
def clean_db(app):
    yield
    with app.app_context():
        for table in reversed(_db.metadata.sorted_tables):
            _db.session.execute(table.delete())
        _db.session.commit()


def register_and_login(client, username="alice", password="password123"):
    client.post("/api/v1/users/register", json={
        "username": username,
        "email": f"{username}@example.com",
        "password": password,
    })
    resp = client.post("/api/v1/users/login", json={
        "username": username,
        "password": password,
    })
    return resp.get_json()["token"]
