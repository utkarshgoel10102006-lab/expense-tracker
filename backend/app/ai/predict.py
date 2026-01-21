import joblib
import numpy as np

model = joblib.load("model.pkl")

def predict_flood(features):
    prob = model.predict_proba([features])[0][1]

    if prob > 0.7:
        return prob, "HIGH"
    elif prob > 0.4:
        return prob, "MEDIUM"
    else:
        return prob, "LOW"
