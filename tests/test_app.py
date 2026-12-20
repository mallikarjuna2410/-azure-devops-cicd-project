import pytest
from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"End-to-End CI/CD Pipeline Project" in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_info_endpoint(client):
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json["platform"] == "GitHub Actions"
    assert response.json["container_registry"] == "GitHub Container Registry"
    assert "Kubernetes Deployment" in response.json["deployment_targets"]