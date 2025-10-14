from weatherapp.models.weather_models import WeatherData
from weatherapp.utils.api_client import fetch_weather


async def get_weather(city):
    data = await fetch_weather(city)

    if data.get("cod") != 200:
        raise ValueError(data.get("massage", "Failed to fetch weather data"))


    return WeatherData(
        city=data["name"],
        temperature=data["main"]["temp"],
        feels_like=data["main"]["feels_like"],
        humidity=data["main"]["humidity"],
        pressure=data["main"]["pressure"],
        weather=data["weather"],
    )