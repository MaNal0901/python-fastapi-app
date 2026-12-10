from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_medicine():
    response = client.get("/medicine")
    assert response.status_code == 200
    assert "medicines" in response.json()