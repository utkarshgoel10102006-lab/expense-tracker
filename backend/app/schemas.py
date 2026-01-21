from pydantic import BaseModel

class PredictionRequest(BaseModel):
    rainfall: float
    elevation: float
    drain_density: float
    past_floods: int

class PredictionResponse(BaseModel):
    probability: float
    risk: str

class ComplaintCreate(BaseModel):
    ward_id: int
    description: str
    latitude: float
    longitude: float

class WardResponse(BaseModel):
    id: int
    name: str
    elevation: float
    drain_density: float
