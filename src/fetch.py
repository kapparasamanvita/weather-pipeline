import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

CITIES = ["Hyderabad", "Mumbai", "Delhi", "Bangalore", "Chennai"]
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather() -> list:
    """Fetch raw weather data from OpenWeatherMap API for all cities."""
    if not API_KEY:
        raise ValueError("OPENWEATHER_API_KEY not set in environment")

    results = []
    for city in CITIES:
        response = requests.get(BASE_URL, params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        })
        response.raise_for_status()  # raises error if API call fails
        data = response.json()
        results.append(data)
        print(f"Fetched: {city}")

    return results


if __name__ == "__main__":
    data = fetch_weather()
    print(json.dumps(data[0], indent=2))  # preview first city
