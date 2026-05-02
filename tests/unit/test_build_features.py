from unittest.mock import MagicMock
from src.api.service import build_features


def test_features_with_geo():

    tx = {
        "amount": 2500,
        "user_id": 123,
        "device_id": "new_device",
        "lat": -23.5,
        "lon": -46.6,
        "merchant_lat": -23.4,
        "merchant_lon": -46.5
    }

    mock_tx = MagicMock()
    mock_tx.dict.return_value = tx

    features = build_features(mock_tx)

    assert "amount" in features
    assert "user_id" in features
    assert "geo_distance" in features