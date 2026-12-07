
from app import app

client = app.test_client()


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_prediction():
    response = client.post(
        "/predict",
        json={"weight": 180}
    )

    assert response.status_code == 200
    assert "predicted_height" in response.json


def test_invalid_weight():
    response = client.post(
        "/predict",
        json={"weight": -10}
    )

    assert response.status_code == 400


def test_missing_weight():
    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 400
