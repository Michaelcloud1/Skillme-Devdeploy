
from unittest.mock import MagicMock

import pytest

import app as app_module


@pytest.fixture
def client():
    app_module.app.config.update(TESTING=True)
    return app_module.app.test_client()


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["project"] == "DevDeploy"


def test_create_note_success(client, monkeypatch):
    mock_connection = MagicMock()
    mock_connection.__enter__.return_value = mock_connection

    mock_connection.execute.return_value.fetchone.return_value = {
        "id": 1,
        "content": "My automated test note",
        "created_at": "2026-12-30T12:00:00Z",
    }

    monkeypatch.setattr(
        app_module,
        "get_db_connection",
        lambda: mock_connection,
    )

    response = client.post(
        "/notes",
        json={"content": "My automated test note"},
    )

    assert response.status_code == 201
    assert response.get_json()["note"]["content"] == "My automated test note"


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"content": ""},
        {"content": "   "},
        {"content": 123},
    ],
)
def test_create_note_rejects_invalid_input(client, payload):
    response = client.post("/notes", json=payload)

    assert response.status_code == 400
    assert "error" in response.get_json()

def test_ci_failure_demo():
    assert 2 + 2 == 5