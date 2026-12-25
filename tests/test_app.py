from fastapi.testclient import TestClient

from app.main import app
from app.metadata import APP_NAME, APP_VERSION

client = TestClient(app)


def test_read_root() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "ok",
    }


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
