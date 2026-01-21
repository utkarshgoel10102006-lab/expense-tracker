import requests
from fastapi import APIRouter

router = APIRouter()

API_KEY = "YOUR_API_KEY"

@router.get("/weather/{lat}/{lon}")
def get_weather(lat: float, lon: float):
    url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    return requests.get(url).json()
