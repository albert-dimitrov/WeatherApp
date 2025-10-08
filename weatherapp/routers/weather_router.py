from fastapi import APIRouter, HTTPException
from weatherapp.models.weather_models import WeatherData
from weatherapp.services.weather_services import get_weather

router = APIRouter(tags=["Weather"])

@router.get("/{city}", response_model=WeatherData)
async def get_weather_data(city: str):
    try:
        return await get_weather(city)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))