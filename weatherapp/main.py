from fastapi import FastAPI
from weatherapp.routers import weather_router

app = FastAPI(title="Weather App", version="1.0")

app.include_router(weather_router.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Weather API!"}

@app.get("/favicon.ico")
async def favicon():
    return {"message": "No favicon"}
