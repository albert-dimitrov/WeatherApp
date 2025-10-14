from pydantic import BaseModel
from typing import List

class WeatherInfo(BaseModel):
    main: str
    description: str
    icon: str


class WeatherData(BaseModel):
    city: str
    temperature: float
    feels_like: float
    humidity: int
    pressure: int
    weather: List[WeatherInfo]