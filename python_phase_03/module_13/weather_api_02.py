import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
load_dotenv()

api_key = os.getenv("WEATHER_API_KEY")
def get_weather(city):
    if not api_key:
        raise ValueError("API key is missing")
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    url = "https://api.openweathermap.org/data/2.5/weather"
    try:
        response = requests.get(url, params= params, timeout =10)
        if response.status_code == 200:
            print(" Success")
        
            data = response.json()
            # print(data)
            weather = {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temperature": data["main"]["temp"],
                    "feels_like": data["main"]["feels_like"],
                    "humidity": data["main"]["humidity"],
                    "description": data["weather"][0]["description"]
                }

            return weather
        elif response.status_code == 404:
            print(" Data not found")
        elif response.status_code == 401:
            print(" Invalid Key")
        else:
            print(f"Unexpected status Code {response.status_code}")
    except requests.exceptions.Timeout:
        print("Request timed out")


print(get_weather("Charlotte"))