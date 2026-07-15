import tkinter as tk
from tkinter import messagebox
import requests

# Open-Meteo APIs (No API Key Required)

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# Weather Codes
weather_codes = {
    0: "Clear Sky ☀",
    1: "Mainly Clear 🌤",
    2: "Partly Cloudy ⛅",
    3: "Overcast ☁",
    45: "Fog 🌫",
    48: "Depositing Fog 🌫",
    51: "Light Drizzle 🌦",
    53: "Moderate Drizzle 🌦",
    55: "Dense Drizzle 🌧",
    61: "Light Rain 🌦",
    63: "Moderate Rain 🌧",
    65: "Heavy Rain 🌧",
    71: "Snow ❄",
    73: "Moderate Snow 🌨",
    75: "Heavy Snow 🌨",
    80: "Rain Showers 🌦",
    81: "Heavy Showers 🌧",
    82: "Violent Rain 🌧",
    95: "Thunderstorm ⛈"
}


def get_weather():

    city = city_entry.get().strip()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name.")
        return

    try:

        geo = requests.get(
            GEOCODE_URL,
            params={"name": city, "count": 1}
        ).json()

        if "results" not in geo:
            messagebox.showerror("Error", "City not found!")
            return

        location = geo["results"][0]

        lat = location["latitude"]
        lon = location["longitude"]
        country = location["country"]
        city_name = location["name"]

        # Get Weather
        weather = requests.get(
            FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": True
            }
        ).json()

        current = weather["current_weather"]

        temp = current["temperature"]
        wind = current["windspeed"]
        code = current["weathercode"]
        time = current["time"]

        condition = weather_codes.get(code, "Unknown")

        result.config(
            text=f"""
📍 City : {city_name}
🌍 Country : {country}

🌡 Temperature : {temp} °C

🌬 Wind Speed : {wind} km/h

☁ Condition : {condition}

🕒 Updated : {time}
"""
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI

root = tk.Tk()
root.title("Weather App")
root.geometry("520x520")
root.resizable(False, False)
root.configure(bg="#14465b")

title = tk.Label(
    root,
    text="🌦 Weather App",
    font=("Arial", 24, "bold"),
    bg="#14465b",
    fg="white"
)
title.pack(pady=20)

result = tk.Label(
    root,
    text="Enter a city name",
    bg="#ebecee",
    fg="Black",
    font=("Arial", 13),
    justify="left"
)
result.pack(pady=20)

city_entry = tk.Entry(
    root,
    font=("Arial", 15),
    width=25
)
city_entry.pack(pady=10)

search = tk.Button(
    root,
    text="Get Weather",
    command=get_weather,
    bg="#EC0D0D",
    fg="white",
    font=("Arial", 13, "bold"),
    padx=20,
    pady=5
)
search.pack(pady=10)

root.mainloop()