import httpx
from decouple import config

async def fetch_weather(city):
    url = f"{config("BASE_URL")}/weather"
    params = {"q": city, "appid": config("API_KEY"), "units": "metric"}

    # print(" DEBUG URL:", url)
    # print(" DEBUG Params:", params)

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        # print(" DEBUG Status:", response.status_code)
        # print(" DEBUG Response Text:", response.text)
        return response.json()
