from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

from src.config import MODEL_PATH


try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    raise RuntimeError("Model not found. Train the model first.") from e


app = FastAPI(
    title="Fake News Detection API",
    version="1.0",
    description="Production-ready ML service for fake news detection"
)


class NewsRequest(BaseModel):
    text: str


class PredictionResponse(BaseModel):
    label: str
    confidence: float


@app.post("/predict", response_model=PredictionResponse)
def predict(request: NewsRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    probs = model.predict_proba([request.text])[0]
    pred_index = int(np.argmax(probs))

    return {
        "label": model.classes_[pred_index],
        "confidence": round(float(probs[pred_index]), 3)
    }
