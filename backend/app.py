
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="CarbonIQ AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "https://carboniq-industrial-simulator.vercel.app",
    "http://192.168.1.111:5500",
    "http://172.18.10.215:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5500"
],

allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the trained AI model
MODEL_PATH = Path(__file__).resolve().parent / "carboniq_model.joblib"
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
model_features = saved_data["features"]


class PredictionInput(BaseModel):
    Usage_kWh: float
    Lagging_Current_Reactive_Power_kVarh: float
    Leading_Current_Reactive_Power_kVarh: float
    CO2_tCO2: float
    Lagging_Current_Power_Factor: float
    Leading_Current_Power_Factor: float
    NSM: int
    WeekStatus: str
    Day_of_week: str


@app.get("/")
def home():
    return {
        "message": "CarbonIQ AI Backend is running!",
        "status": "success"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict-load-type")
def predict_load_type(data: PredictionInput):

    input_data = pd.DataFrame([{
        "Usage_kWh": data.Usage_kWh,
        "Lagging_Current_Reactive.Power_kVarh": data.Lagging_Current_Reactive_Power_kVarh,
        "Leading_Current_Reactive_Power_kVarh": data.Leading_Current_Reactive_Power_kVarh,
        "CO2(tCO2)": data.CO2_tCO2,
        "Lagging_Current_Power_Factor": data.Lagging_Current_Power_Factor,
        "Leading_Current_Power_Factor": data.Leading_Current_Power_Factor,
        "NSM": data.NSM,
        "WeekStatus": data.WeekStatus,
        "Day_of_week": data.Day_of_week
    }])

    input_data = pd.get_dummies(
        input_data,
        columns=["WeekStatus", "Day_of_week"]
    )

    input_data = input_data.reindex(
        columns=model_features,
        fill_value=0
    )

    prediction = model.predict(input_data)[0]

    return {
        "predicted_load_type": str(prediction),
        "message": "Load type predicted successfully"
    }
