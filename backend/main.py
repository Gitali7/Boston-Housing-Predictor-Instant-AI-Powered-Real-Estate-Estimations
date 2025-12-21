import pickle
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os

app = FastAPI(title="Boston Housing Predictor")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Model
MODEL_PATH = "model_artifact.pkl"
model = None

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        try:
            with open(MODEL_PATH, "rb") as f:
                model = pickle.load(f)
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
    else:
        print(f"Warning: Model file not found at {MODEL_PATH}. Prediction will fail.")

class HousingFeatures(BaseModel):
    CRIM: float
    RM: float
    LSTAT: float

@app.post("/predict")
def predict_price(features: HousingFeatures):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Prepare dataframe for LinearRegression
    input_data = pd.DataFrame([features.dict()])
    
    try:
        prediction = model.predict(input_data)
        price = float(prediction[0])
        
        # Explainable AI: Calculate Feature Contributions
        # Since it's Linear Regression: Contribution = Feature_Value * Coefficient
        # We also have an intercept (Base Price)
        
        coefficients = model.coef_
        intercept = model.intercept_
        
        # Feature order matches training: ['CRIM', 'RM', 'LSTAT']
        # features dictionary is not ordered reliably in older python, best to use the dataframe columns
        
        contributions = {}
        
        # Base Price
        contributions['Base Price'] = float(intercept) * 1000
        
        # CRIM
        contrib_crim = features.CRIM * coefficients[0] * 1000
        contributions['Crime Penalty'] = contrib_crim
        
        # RM
        contrib_rm = features.RM * coefficients[1] * 1000
        contributions['Rooms Bonus'] = contrib_rm
        
        # LSTAT
        contrib_lstat = features.LSTAT * coefficients[2] * 1000
        contributions['Status Impact'] = contrib_lstat

        return {
            "estimated_price_1000s": price, 
            "estimated_price_raw": price * 1000,
            "breakdown": contributions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"status": "ok", "message": "Boston Housing Predictor API is running"}

from fastapi.staticfiles import StaticFiles

# Mount the frontend directory to serve static files (CSS, JS, HTML)
# 'html=True' allows serving index.html automatically at /
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
