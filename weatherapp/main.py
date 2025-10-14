from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from weatherapp.routers import weather_router

app = FastAPI(title="Weather App", version="1.0")

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(weather_router.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Weather API!"}

@app.get("/favicon.ico")
async def favicon():
    return {"message": "No favicon"}
