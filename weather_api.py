import os
import requests
from dotenv import load_dotenv

# Load .env file once
load_dotenv()

# Read API key
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("API_KEY not found. Make sure .env file is in same folder as app.py and contains API_KEY=your_key")

BASE_CURRENT = "https://api.openweathermap.org/data/2.5/weather"
BASE_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"

def _call_api(url, params):
    resp = requests.get(url, params=params, timeout=10)

    try:
        resp.raise_for_status()
    except requests.exceptions.HTTPError as e:
        try:
            err = resp.json()
            msg = err.get("message") or err
        except Exception:
            msg = resp.text
        raise RuntimeError(f"OpenWeatherMap API error ({resp.status_code}): {msg}") from e

    return resp.json()

def get_weather(city: str, units: str = "metric"):
    params = {"q": city, "appid": API_KEY, "units": units}
    return _call_api(BASE_CURRENT, params)

def get_forecast(city: str, units: str = "metric"):
    params = {"q": city, "appid": API_KEY, "units": units}
    return _call_api(BASE_FORECAST, params)


