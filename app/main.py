from fastapi import FastAPI, UploadFile, File
import pandas as pd
from app.schema import Transaction
from app.model import predict
from app.explain import explain
from app.utils import format_response

app = FastAPI(title="Fraud Detection API (XGBoost + SHAP)")

FEATURE_NAMES = [f"V{i}" for i in range(1, 31)]

@app.get("/")
def home():
    return {"message": "Fraud Detection API running"}

@app.post("/predict")
def predict_fraud(txn: Transaction):
    pred, prob = predict(txn.features)
    explanation = explain(txn.features, FEATURE_NAMES)
    return format_response(pred, prob, explanation)

# NEW: Batch prediction using real CSV data + CSV download
from fastapi.responses import FileResponse
import uuid

@app.post("/predict-batch")
def predict_batch(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    results = []

    for _, row in df.iterrows():
        features = row.values.tolist()
        pred, prob = predict(features)
        explanation = explain(features, FEATURE_NAMES)
        results.append({
            "fraud": bool(pred),
            "confidence": float(prob)
        })

    result_df = pd.DataFrame(results)
    output_file = f"predictions_{uuid.uuid4().hex}.csv"
    result_df.to_csv(output_file, index=False)

    return FileResponse(output_file, media_type='text/csv', filename="predictions.csv")