"""
Main entry point for the weather pipeline.
Run: python -m src.main
"""
from src.fetch import fetch_weather
from src.transform import transform_weather, validate
from src.load import load_records


def run():
    print("=== Weather Pipeline Starting ===")
    raw = fetch_weather()
    transformed = transform_weather(raw)
    clean = validate(transformed)
    load_records(clean)
    print("=== Pipeline Complete ===")


if __name__ == "__main__":
    run()
