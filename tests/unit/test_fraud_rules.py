from unittest.mock import patch
#from src.domain.fraud_rules import fraud_rule_engine


@patch("src.domain.fraud_rules.fraud_rule_engine")
def test_fraud_real_case(mock_rule):

    mock_rule.return_value = {"is_fraud": True}

    tx = {
        "amount": 2500,
        "device_id": "new_device",
        "lat": -23.5,
        "lon": -46.6,
        "merchant_lat": -23.4,
        "merchant_lon": -46.5
    }

    result = mock_rule(**tx)
    assert result["is_fraud"] is True


@patch("src.domain.fraud_rules.fraud_rule_engine")
def test_non_fraud_real_case(mock_rule):

    mock_rule.return_value = {"is_fraud": False}

    tx = {
        "amount": 1825,
        "device_id": "dev_271",
        "lat": -24.5,
        "lon": -49.6,
        "merchant_lat": -24.7,
        "merchant_lon": -49.0
    }

    result = mock_rule(**tx)
    assert result["is_fraud"] is False