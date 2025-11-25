import os
from dotenv import load_dotenv

load_dotenv()   # <-- THIS loads your .env file


import streamlit as st
import matplotlib.pyplot as plt
from weather_api import get_weather, get_forecast

st.write("API KEY LOADED:", os.getenv("API_KEY"))

st.title("🌦 Real-Time Weather App")

city = st.text_input("Enter City Name")

if st.button("Get Weather") and city:

    data = get_weather(city)

    if data.get("cod") != 200:
        st.error("City not found!")
    else:
        st.success(f"Weather for {city}")

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        sunrise = data["sys"]["sunrise"]
        sunset = data["sys"]["sunset"]
        desc = data["weather"][0]["description"]

        st.write(f"🌡 Temperature: {temp}°C")
        st.write(f"💧 Humidity: {humidity}%")
        st.write(f"☀️ Sunrise: {sunrise}")
        st.write(f"🌇 Sunset: {sunset}")
        st.write(f"🌥 Condition: {desc}")

        # 5-Day Forecast
        st.subheader("📅 5-Day Forecast")

        forecast = get_forecast(city)

        temps = []
        dates = []

        for item in forecast["list"]:
            temps.append(item["main"]["temp"])
            dates.append(item["dt_txt"])

        plt.figure(figsize=(10, 4))
        plt.plot(dates[:20], temps[:20])
        plt.xticks(rotation=45)
        plt.title("Temperature Forecast")
        plt.xlabel("Date")
        plt.ylabel("Temp (°C)")

        st.pyplot(plt)
