import pytest
from src.transform import transform_weather, validate

MOCK_API_RESPONSE = [
    {
        "name": "Hyderabad",
        "sys": {"country": "IN"},
        "main": {"temp": 32.5, "feels_like": 35.0, "humidity": 60},
        "weather": [{"description": "clear sky"}],
        "wind": {"speed": 3.2}
    },
    {
        "name": "Mumbai",
        "sys": {"country": "IN"},
        "main": {"temp": 29.1, "feels_like": 31.0, "humidity": 80},
        "weather": [{"description": "haze"}],
        "wind": {"speed": 5.1}
    }
]


def test_transform_returns_correct_keys():
    result = transform_weather(MOCK_API_RESPONSE)
    expected_keys = {
        "city", "country", "temp_celsius", "feels_like",
        "humidity_pct", "condition", "wind_speed_ms", "fetched_at"
    }
    assert set(result[0].keys()) == expected_keys


def test_transform_maps_values_correctly():
    result = transform_weather(MOCK_API_RESPONSE)
    assert result[0]["city"] == "Hyderabad"
    assert result[0]["temp_celsius"] == 32.5
    assert result[0]["humidity_pct"] == 60
    assert result[1]["city"] == "Mumbai"


def test_transform_includes_fetched_at():
    result = transform_weather(MOCK_API_RESPONSE)
    assert result[0]["fetched_at"] is not None
    assert len(result[0]["fetched_at"]) > 0


def test_validate_keeps_valid_records():
    records = transform_weather(MOCK_API_RESPONSE)
    result = validate(records)
    assert len(result) == 2


def test_validate_drops_null_temp():
    bad = {"city": "BadCity", "temp_celsius": None, "country": "IN",
           "feels_like": None, "humidity_pct": None, "condition": "",
           "wind_speed_ms": None, "fetched_at": ""}
    good = transform_weather(MOCK_API_RESPONSE)
    result = validate(good + [bad])
    assert len(result) == 2


def test_validate_drops_missing_city():
    bad = {"city": "", "temp_celsius": 30.0, "country": "IN",
           "feels_like": 32.0, "humidity_pct": 70, "condition": "sunny",
           "wind_speed_ms": 2.0, "fetched_at": "2024-01-01"}
    good = transform_weather(MOCK_API_RESPONSE)
    result = validate(good + [bad])
    assert len(result) == 2
