import os

HISTORY_FILE = "weather_history.txt"


def save_city(city):
    city = city.strip()

    if not city:
        return

    try:
        existing_cities = get_history()

        # Avoid saving the same city repeatedly
        if city.lower() not in [c.lower() for c in existing_cities]:
            with open(HISTORY_FILE, "a", encoding="utf-8") as file:
                file.write(city + "\n")

    except OSError:
        pass


def get_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]

    except OSError:
        return []


def clear_history():
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8"):
            pass
    except OSError:
        pass