from fastapi import APIRouter
from app.ai.predict import predict_flood

router = APIRouter()

@router.post("/predict")
def predict(data: dict):
    features = [
        data["rainfall"],
        data["elevation"],
        data["drain_density"],
        data["past_floods"]
    ]
    prob, risk = predict_flood(features)
    return {"probability": prob, "risk": risk}
