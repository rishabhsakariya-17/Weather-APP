import os

import streamlit as st
import requests

try:
    from dotenv import load_dotenv

    load_dotenv()
except ModuleNotFoundError:
    pass

st.set_page_config(page_title="Weather App", page_icon="❤️")

API_KEY = st.secrets.get("OPENWEATHER_API_KEY") or os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    st.error(
        "OPENWEATHER_API_KEY is not set. Add it to Streamlit Cloud secrets "
        "or to your local .env file."
    )
    st.stop()

st.title("Weather App ⛅")
st.write("Welcome to the Weather App! This app allows you to check the current weather conditions for any city")

city = st.text_input("Enter a city name:")
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if(st.button("Get Weather")):
    response = requests.get(API_URL)
    if (response.status_code == 200):    
        data = response.json()
        #st.write(data) for printing the entire API response in the streamlit app for debugging purposes

        #fetching the required data from the API response like variables temperature, humidity, wind, weather and country

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        weather = data["weather"][0]["main"]
        country = data["sys"]["country"]

        st.subheader(f"Weather in {city}, {country}")
        st.success(f"the weather is successfully fetched.")
        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
        col1.metric("Temperature", f"🌡️{temperature}°")
        col2.metric("Humidity", f"💧{humidity}%")
        col3.metric("Wind Speed", f"💨{wind_speed} m/s")  
        col4.metric("Weather", f"⛅{weather}")
    else:
        st.error("City not found. Please check the city name and try again.")

