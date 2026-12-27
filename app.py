import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Engine RUL API")
model = joblib.load("model.joblib")          # loaded once, at startup
features = [f"s{i}" for i in range(1, 22)]

class Reading(BaseModel):
    sensors: list[float] = Field(min_length=21, max_length=21)  # s1 to s21

@app.post("/predict")
def predict(reading: Reading):
    data = pd.DataFrame([reading.sensors], columns=features)
    rul = float(model.predict(data)[0])
    return {"rul_cycles": round(rul, 1), "note": "125 means 125 or more"}