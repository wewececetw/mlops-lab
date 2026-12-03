from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_predict():
    r = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert r.status_code == 200
    assert "prediction" in r.json()
    assert isinstance(r.json()["prediction"],int)
def test_predict_miss_features():
    r = client.post("/predict", json={})
    assert r.status_code == 422