from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import joblib
import boto3
import os
import io
import yaml
from src.model_inference import predict_future

app = FastAPI(title="SECA Prediction API")

class PredictRequest(BaseModel):
    last_timestamp: str  # ISO timestamp
    periods: Optional[int] = 24

# load config
cfg_path = os.path.join(os.path.dirname(__file__), "config.yaml")
with open(cfg_path) as f:
    cfg = yaml.safe_load(f)

MODEL_LOCAL = os.path.join(os.getcwd(), "models", "forecast_model.pkl")


def download_model_from_s3():
    s3 = boto3.client('s3', region_name=cfg.get('region'))
    bucket = cfg['s3_bucket']
    key = cfg['model_key']
    if not os.path.exists("/app/models"):
        os.makedirs("/app/models", exist_ok=True)
    s3.download_file(bucket, key, MODEL_LOCAL)

# on startup, try to fetch model (in production use ECR/ECS and EFS or bake model into image)
@app.on_event("startup")
def startup_event():
    try:
        download_model_from_s3()
    except Exception as e:
        # fallback to local model if present
        pass

model = None
if os.path.exists(MODEL_LOCAL):
    model = joblib.load(MODEL_LOCAL)

@app.post("/predict")
def predict(req: PredictRequest):
    global model
    if model is None:
        return {"error": "model not loaded"}
    preds = predict_future(model, req.last_timestamp, periods=req.periods)
    return {"predictions": preds}
