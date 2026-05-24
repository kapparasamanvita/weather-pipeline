from datetime import datetime, timezone


def transform_weather(raw_data: list) -> list:
    """
    Transform raw API response into clean, flat records.
    Only keeps fields we actually need.
    """
    cleaned = []
    for record in raw_data:
        cleaned.append({
            "city": record["name"],
            "country": record["sys"]["country"],
            "temp_celsius": record["main"]["temp"],
            "feels_like": record["main"]["feels_like"],
            "humidity_pct": record["main"]["humidity"],
            "condition": record["weather"][0]["description"],
            "wind_speed_ms": record["wind"]["speed"],
            "fetched_at": datetime.now(timezone.utc).isoformat()
        })
    return cleaned


def validate(records: list) -> list:
    """Drop any record missing critical fields."""
    valid = [
        r for r in records
        if r.get("temp_celsius") is not None
        and r.get("city")
    ]
    dropped = len(records) - len(valid)
    if dropped > 0:
        print(f"Warning: dropped {dropped} invalid records")
    print(f"Validated: {len(valid)}/{len(records)} records")
    return valid
