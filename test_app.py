from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_prediction_is_in_range():
    sample = [518.67, 643.54, 1601.41, 1427.2, 14.62, 21.61, 551.25,
              2388.32, 9033.22, 1.3, 48.25, 520.08, 2388.32, 8110.93,
              8.5113, 0.03, 396, 2388, 100.0, 38.48, 22.9649]
    response = client.post("/predict", json={"sensors": sample})
    assert response.status_code == 200
    assert 0 <= response.json()["rul_cycles"] <= 125

def test_wrong_input_is_rejected():
    response = client.post("/predict", json={"sensors": [1, 2, 3]})
    assert response.status_code == 422