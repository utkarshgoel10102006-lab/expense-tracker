from fastapi import APIRouter
from app.schemas import ComplaintCreate

router = APIRouter(prefix="/complaints", tags=["Complaints"])

complaints_db = []

@router.post("/")
def add_complaint(complaint: ComplaintCreate):
    complaints_db.append(complaint)
    return {"message": "Complaint registered successfully"}
