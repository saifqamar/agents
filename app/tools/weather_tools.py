import requests
import os
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(location: str) -> str:
    """Fetch weather data for a given city."""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&APPID={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if data.get("cod") != 200:
        return f"Couldn't find weather data for {location}."
    
    temp = data["main"]["temp"]
    description = data["weather"][0]["description"]
    city = data["name"]
    return f"In {city}, it’s {temp}°C with {description}."
    # return f"Weather data for {location} is currently unavailable."