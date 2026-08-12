import requests
from config import API_KEY

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 200:
            return response.json()

        if response.status_code == 401:
            return {"error": "Invalid API key."}

        if response.status_code == 404:
            return {"error": "City not found."}

        return {"error": "Unable to get weather information."}

    except requests.exceptions.RequestException:
        return {"error": "No internet connection or server unavailable."}