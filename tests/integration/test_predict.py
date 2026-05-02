import pytest
from unittest.mock import patch

@patch("src.api.main.fraud_rule_engine")
async def test_predict_fraud_case(mock_rule, client):

    mock_rule.return_value = (0.9, True)

    response = client.post("/predict", json=payload)

    assert response.status_code == 200



@patch("src.api.main.fraud_rule_engine")
async def test_predict_non_fraud_case(mock_rule, client):

    mock_rule.return_value = (0.1, False)

    payload = {
        "amount": 1825,
        "user_id": 103,
        "device_id": "dev_271",
        "lat": -24.5,
        "lon": -49.6,
        "merchant_lat": -24.7,
        "merchant_lon": -49.0
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    assert response.status_code == 200
    assert response.json()["is_fraud"] is False

