import pytest
from unittest.mock import patch


@patch("src.api.main.send_email")
@patch("src.api.main.fraud_rule_engine")
@patch("src.api.main.send_fraud_event")
@patch("src.api.main.save_prediction")
def test_airflow_fraud_flow(
    mock_save,
    mock_kafka,
    mock_rule,
    mock_email,
    client
):

    mock_rule.return_value = (0.9, True)

    payload = {
        "amount": 2500,
        "user_id": 123,
        "device_id": "new_device",
        "lat": -23.5,
        "lon": -46.6,
        "merchant_lat": -23.4,
        "merchant_lon": -46.5
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    mock_save.assert_called_once()
    mock_kafka.assert_called_once()
    mock_email.assert_called_once()



@patch("src.api.main.send_email")
@patch("src.api.main.fraud_rule_engine")
@patch("src.stream.send_fraud_event")
@patch("src.api.main.save_prediction")
def test_airflow_non_fraud_flow(
    mock_save,
    mock_kafka,
    mock_rule,
    mock_email,
    client
):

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

    mock_save.assert_called_once()

    assert not mock_kafka.called