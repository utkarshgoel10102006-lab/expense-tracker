from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Ward(Base):
    __tablename__ = "wards"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    elevation = Column(Float)
    drain_density = Column(Float)

class FloodPrediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True)
    ward_id = Column(Integer)
    probability = Column(Float)
    risk_level = Column(String)
