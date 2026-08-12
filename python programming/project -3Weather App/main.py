import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from weather import get_weather
from history import save_city, get_history, clear_history


# --------------------------------------------------
# WEATHER SEARCH
# --------------------------------------------------

def search_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning(
            "Missing City",
            "Please enter a city name."
        )
        return

    result = get_weather(city)

    if result is None:
        messagebox.showerror(
            "Error",
            "Unable to connect to the weather service."
        )
        return

    if "error" in result:
        messagebox.showerror(
            "Weather Error",
            result["error"]
        )
        return

    display_weather(result)
    save_city(city)
    update_history()


# --------------------------------------------------
# DISPLAY WEATHER
# --------------------------------------------------

def display_weather(data):

    city_name = data["name"]
    country = data["sys"]["country"]

    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    pressure = data["main"]["pressure"]

    wind_speed = data["wind"]["speed"]

    condition = data["weather"][0]["main"]
    description = data["weather"][0]["description"]

    weather_icon = get_weather_icon(condition)

    city_label.config(
        text=f"{weather_icon}  {city_name}, {country}"
    )

    temperature_label.config(
        text=f"{temperature:.1f}°C"
    )

    condition_label.config(
        text=f"{condition} - {description.title()}"
    )

    feels_label.config(
        text=f"Feels Like: {feels_like:.1f}°C"
    )

    humidity_label.config(
        text=f"Humidity: {humidity}%"
    )

    wind_label.config(
        text=f"Wind Speed: {wind_speed} m/s"
    )

    pressure_label.config(
        text=f"Pressure: {pressure} hPa"
    )

    time_label.config(
        text=f"Updated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}"
    )


# --------------------------------------------------
# WEATHER ICON
# --------------------------------------------------

def get_weather_icon(condition):

    icons = {
        "Clear": "☀️",
        "Clouds": "☁️",
        "Rain": "🌧️",
        "Drizzle": "🌦️",
        "Thunderstorm": "⛈️",
        "Snow": "❄️",
        "Mist": "🌫️",
        "Smoke": "🌫️",
        "Haze": "🌫️",
        "Dust": "🌪️",
        "Fog": "🌫️",
        "Sand": "🌪️",
        "Ash": "🌋",
        "Squall": "💨",
        "Tornado": "🌪️"
    }

    return icons.get(condition, "🌤️")


# --------------------------------------------------
# HISTORY
# --------------------------------------------------

def update_history():

    history_list.delete(0, tk.END)

    cities = get_history()

    for city in cities:
        history_list.insert(tk.END, city)


def search_selected_city(event=None):

    selected = history_list.curselection()

    if not selected:
        return

    city = history_list.get(selected[0])

    city_entry.delete(0, tk.END)
    city_entry.insert(0, city)

    search_weather()


def clear_search_history():

    clear_history()
    update_history()

    messagebox.showinfo(
        "History",
        "Search history has been cleared."
    )


# --------------------------------------------------
# EXIT
# --------------------------------------------------

def exit_application():

    root.destroy()


# --------------------------------------------------
# MAIN WINDOW
# --------------------------------------------------

root = tk.Tk()

root.title("Weather App")

root.geometry("700x750")

root.resizable(False, False)

root.configure(bg="#EAF4FB")


# --------------------------------------------------
# TITLE
# --------------------------------------------------

title_label = tk.Label(
    root,
    text="Weather App",
    font=("Segoe UI", 26, "bold"),
    bg="#EAF4FB",
    fg="#1F4E79"
)

title_label.pack(pady=(20, 5))


subtitle_label = tk.Label(
    root,
    text="Live Weather Information",
    font=("Segoe UI", 11),
    bg="#EAF4FB",
    fg="#555555"
)

subtitle_label.pack(pady=(0, 20))


# --------------------------------------------------
# SEARCH FRAME
# --------------------------------------------------

search_frame = tk.Frame(
    root,
    bg="#EAF4FB"
)

search_frame.pack()


city_entry = tk.Entry(
    search_frame,
    width=30,
    font=("Segoe UI", 13),
    justify="center"
)

city_entry.pack(
    side="left",
    padx=5
)

city_entry.bind(
    "<Return>",
    lambda event: search_weather()
)


search_button = tk.Button(
    search_frame,
    text="Search",
    command=search_weather,
    bg="#3498DB",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=10,
    cursor="hand2"
)

search_button.pack(
    side="left",
    padx=5
)


# --------------------------------------------------
# WEATHER CARD
# --------------------------------------------------

weather_card = tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)

weather_card.pack(
    padx=40,
    pady=25,
    fill="x"
)


city_label = tk.Label(
    weather_card,
    text="🌤️  Search for a city",
    font=("Segoe UI", 18, "bold"),
    bg="white",
    fg="#1F4E79"
)

city_label.pack(pady=(20, 5))


temperature_label = tk.Label(
    weather_card,
    text="--°C",
    font=("Segoe UI", 42, "bold"),
    bg="white",
    fg="#2C3E50"
)

temperature_label.pack(pady=5)


condition_label = tk.Label(
    weather_card,
    text="Weather Condition",
    font=("Segoe UI", 14),
    bg="white",
    fg="#555555"
)

condition_label.pack(pady=5)


feels_label = tk.Label(
    weather_card,
    text="Feels Like: --°C",
    font=("Segoe UI", 11),
    bg="white"
)

feels_label.pack(pady=3)


humidity_label = tk.Label(
    weather_card,
    text="Humidity: --%",
    font=("Segoe UI", 11),
    bg="white"
)

humidity_label.pack(pady=3)


wind_label = tk.Label(
    weather_card,
    text="Wind Speed: -- m/s",
    font=("Segoe UI", 11),
    bg="white"
)

wind_label.pack(pady=3)


pressure_label = tk.Label(
    weather_card,
    text="Pressure: -- hPa",
    font=("Segoe UI", 11),
    bg="white"
)

pressure_label.pack(pady=3)


time_label = tk.Label(
    weather_card,
    text="Updated: --",
    font=("Segoe UI", 9),
    bg="white",
    fg="#777777"
)

time_label.pack(pady=(10, 20))


# --------------------------------------------------
# HISTORY SECTION
# --------------------------------------------------

history_title = tk.Label(
    root,
    text="Search History",
    font=("Segoe UI", 14, "bold"),
    bg="#EAF4FB",
    fg="#1F4E79"
)

history_title.pack(pady=(5, 5))


history_frame = tk.Frame(
    root,
    bg="#EAF4FB"
)

history_frame.pack()


history_list = tk.Listbox(
    history_frame,
    width=45,
    height=6,
    font=("Segoe UI", 10)
)

history_list.pack(
    side="left",
    padx=5
)

history_list.bind(
    "<Double-Button-1>",
    search_selected_city
)


scrollbar = tk.Scrollbar(
    history_frame,
    command=history_list.yview
)

scrollbar.pack(
    side="right",
    fill="y"
)

history_list.config(
    yscrollcommand=scrollbar.set
)


# --------------------------------------------------
# HISTORY BUTTONS
# --------------------------------------------------

history_buttons = tk.Frame(
    root,
    bg="#EAF4FB"
)

history_buttons.pack(pady=10)


clear_button = tk.Button(
    history_buttons,
    text="Clear History",
    command=clear_search_history,
    bg="#E74C3C",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=15
)

clear_button.pack(
    side="left",
    padx=5
)


exit_button = tk.Button(
    history_buttons,
    text="Exit",
    command=exit_application,
    bg="#555555",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=15
)

exit_button.pack(
    side="left",
    padx=5
)


# --------------------------------------------------
# LOAD HISTORY
# --------------------------------------------------

update_history()


# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

root.mainloop()