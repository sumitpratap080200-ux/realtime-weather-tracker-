"""
Weather App with Live OpenWeather API
Run: python main.py
"""
import os
import time
from datetime import datetime
from typing import Optional, Dict, Any, List

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY", "").strip()
BASE_URL = "https://api.openweathermap.org/data/2.5"
TIMEOUT = 10
CACHE_SECONDS = 300

# Small in-memory cache to reduce repeated API calls.
_cache: Dict[str, tuple] = {}


class WeatherAPIError(Exception):
    """Raised when OpenWeather returns an API or data error."""


def _request(endpoint: str, city: str) -> Optional[Dict[str, Any]]:
    """Call OpenWeather and return parsed JSON, or None after a clear error."""
    if not API_KEY or API_KEY == "your_key_here":
        print("API key missing. Add OPENWEATHER_KEY to your .env file.")
        return None

    cache_key = f"{endpoint}:{city.lower()}"
    cached = _cache.get(cache_key)
    if cached and time.time() - cached[0] < CACHE_SECONDS:
        return cached[1]

    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            timeout=TIMEOUT,
        )
    except requests.exceptions.Timeout:
        print("The weather service took too long to respond. Please try again.")
        return None
    except requests.exceptions.RequestException as exc:
        print(f"Network problem: {exc}")
        return None

    if response.status_code == 404:
        print(f"City '{city}' was not found. Check the spelling and try again.")
        return None
    if response.status_code == 401:
        print("Invalid or not-yet-active API key (401). Check your key; a new key may take a few hours to activate.")
        return None
    if response.status_code != 200:
        print(f"Weather API error: HTTP {response.status_code}.")
        return None

    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError:
        print("The weather service returned an invalid response.")
        return None

    _cache[cache_key] = (time.time(), data)
    return data


def get_current_weather(city: str) -> Optional[Dict[str, Any]]:
    return _request("weather", city)


def get_forecast(city: str) -> Optional[Dict[str, Any]]:
    return _request("forecast", city)


def _safe_float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def display_weather(data: Dict[str, Any]) -> None:
    """Print current conditions using safe dictionary access."""
    name = data.get("name", "Unknown city")
    main = data.get("main") or {}
    weather_list = data.get("weather") or [{}]
    weather = weather_list[0] if weather_list else {}
    wind = data.get("wind") or {}

    print("\n" + "=" * 48)
    print(f" CURRENT WEATHER: {name}")
    print("=" * 48)
    print(f"Temperature : {_safe_float(main.get('temp')):.1f} °C")
    print(f"Feels like  : {_safe_float(main.get('feels_like')):.1f} °C")
    print(f"Humidity    : {main.get('humidity', 'N/A')}%")
    print(f"Condition   : {weather.get('description', 'N/A').title()}")
    print(f"Wind speed  : {_safe_float(wind.get('speed')):.1f} m/s")
    print("=" * 48)


def daily_forecast_entries(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Select one forecast entry for each date (prefer entries near 12:00)."""
    entries = data.get("list") or []
    chosen: Dict[str, Dict[str, Any]] = {}
    for entry in entries:
        timestamp = entry.get("dt")
        if not timestamp:
            continue
        date = datetime.fromtimestamp(timestamp).date().isoformat()
        if date not in chosen:
            chosen[date] = entry
        else:
            old_hour = datetime.fromtimestamp(chosen[date]["dt"]).hour
            new_hour = datetime.fromtimestamp(timestamp).hour
            if abs(new_hour - 12) < abs(old_hour - 12):
                chosen[date] = entry
    return list(chosen.values())[:5]


def display_forecast(data: Dict[str, Any]) -> None:
    city = (data.get("city") or {}).get("name", "Selected city")
    print(f"\n5-DAY FORECAST: {city}")
    print("-" * 70)
    print(f"{'DATE':<14}{'TEMP':<13}{'CONDITION'}")
    print("-" * 70)
    entries = daily_forecast_entries(data)
    if not entries:
        print("Forecast information is unavailable.")
        return
    for entry in entries:
        date = datetime.fromtimestamp(entry.get("dt", 0)).strftime("%d %b %Y")
        main = entry.get("main") or {}
        weather_list = entry.get("weather") or [{}]
        condition = (weather_list[0] or {}).get("description", "N/A").title()
        temp = _safe_float(main.get("temp"))
        print(f"{date:<14}{(f'{temp:.1f} °C'):<13}{condition}")
    print("-" * 70)


def main() -> None:
    print("=" * 48)
    print("       LIVE WEATHER APP - OPENWEATHER")
    print("=" * 48)
    if not API_KEY:
        print("Setup required: create a .env file and add your OpenWeather API key.")
        print("See README.md for instructions.")
        return

    while True:
        city = input("\nEnter city name (press Enter to exit): ").strip()
        if not city:
            print("Thank you for using the Weather App. Goodbye!")
            break

        current = get_current_weather(city)
        if current is None:
            continue
        display_weather(current)

        forecast = get_forecast(city)
        if forecast is not None:
            display_forecast(forecast)


if __name__ == "__main__":
    main()
