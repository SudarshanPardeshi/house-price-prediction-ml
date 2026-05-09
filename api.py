from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Create FastAPI app
app = FastAPI(
    title="House Price Prediction API",
    description="FastAPI backend for House Price Prediction using Machine Learning",
    version="1.0"
)

# Load trained model
model = joblib.load("best_house_price_model.pkl")

# Load model columns
model_columns = joblib.load("model_columns.pkl")


# Input schema
class HouseData(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    stories: int
    mainroad: str
    guestroom: str
    basement: str
    hotwaterheating: str
    airconditioning: str
    parking: int
    prefarea: str
    furnishingstatus: str


# Home route
@app.get("/")
def home():
    return {
        "message": "House Price Prediction API is running successfully"
    }


# Prediction route
@app.post("/predict")
def predict_price(data: HouseData):

    # Convert input to dataframe
    input_data = pd.DataFrame([data.dict()])

    # One-hot encoding
    input_encoded = pd.get_dummies(input_data)

    # Match training columns
    input_encoded = input_encoded.reindex(
        columns=model_columns,
        fill_value=0
    )

    # Prediction
    prediction = model.predict(input_encoded)[0]

    return {
        "predicted_house_price": round(float(prediction), 2)
    }