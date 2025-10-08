from pydantic import BaseModel


class WeatherData(BaseModel):
    city: str
    temperature: float
    feels_like: float
    humidity: int
    pressure: int