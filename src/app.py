from fastapi import FastAPI
import joblib
import pandas as pd
from pydantic import BaseModel

# 1. Initialize the API
app = FastAPI(title="Sales Forecasting API")

# 2. Load the winning model and the features list
# Make sure these paths match where you saved your files!
model = joblib.load('../models/best_xgboost_model.joblib')
model_features = joblib.load('../models/model_features.joblib')

# 3. Define the input format for the API
class PredictionInput(BaseModel):
    DayOfWeek: int
    Month: int
    IsHoliday: int
    Lag_1: float
    Lag_7: float
    Lag_30: float
    Rolling_Mean_7: float
    Rolling_Std_7: float

@app.get("/")
def home():
    return {"message": "Sales Forecasting API is running!"}

@app.post("/predict")
def predict(data: PredictionInput):
    # Convert input data to a DataFrame
    input_dict = data.dict()
    input_df = pd.DataFrame([input_dict])
    
    # Ensure columns are in the correct order for the model
    input_df = input_df[model_features]
    
    # Make prediction
    prediction = model.predict(input_df)
    
    return {"predicted_sales": float(prediction[0])}