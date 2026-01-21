from fastapi import FastAPI
from app.routes import weather, prediction

app = FastAPI()

app.include_router(weather.router)
app.include_router(prediction.router)
