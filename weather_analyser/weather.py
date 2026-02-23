import requests
from geopy.geocoders import Nominatim
from datetime import timedelta, datetime
import pandas as pd
from matplotlib import pyplot as plt
import os

def get_coordinates(address):
    geolocator = Nominatim(user_agent="weather_app")
    location = geolocator.geocode(address)
    return location.latitude, location.longitude

global response
def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    print(f"API Response Status: {response.status_code}")
    data = response.json()
    return data

def get_weather_in_a_timeframe(latitude, longitude, start_date, end_date):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(url)
    print(f"API Response Status: {response.status_code}")
    data = response.json()
    return data

def get_one_week_forecast(address, start_date = datetime.now()):
    latitude, longitude = get_coordinates(address)
    # Calculate dates
    today = start_date
    week_ago = today - timedelta(days=7)

    # Format dates for API (YYYY-MM-DD)
    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    # Get Paris weather for past week
    weather_data = get_weather_in_a_timeframe(latitude, longitude, start_date, end_date)
    return weather_data



#------------------------------------------------


# We need coordinates to get weather data
latitude, longitude = get_coordinates("4444 felix way apt 1274, frisco, Texas")
print(f"Coordinates: Latitude={latitude}, Longitude={longitude}")
# Build the API URL with our parameters
data = get_weather(latitude, longitude)
print(data)
data["current"]["temperature_2m"]
# Get weather data for the past week
weekly_weather_at_my_home = get_one_week_forecast("4444 felix way apt 1274, frisco, Texas")
print(weekly_weather_at_my_home)

df = pd.DataFrame({
    "date": weekly_weather_at_my_home["daily"]["time"],
    "max_temp": weekly_weather_at_my_home["daily"]["temperature_2m_max"],
    "min_temp": weekly_weather_at_my_home["daily"]["temperature_2m_min"]
})


# ---------------------Plotting the data----------------------

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["max_temp"], label="Max Temperature", marker='D')
# plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["min_temp"], label="Min Temperature", marker='o')
plt.title("Daily Max and Min Temperatures")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()


os.path.exists("weather_data.csv")
df.to_csv("weather_data.csv", index=False)