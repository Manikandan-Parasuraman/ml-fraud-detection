import joblib
import numpy as np

model = joblib.load("model/xgb_fraud_model.pkl")

def predict(data):
    arr = np.array(data).reshape(1, -1)
    pred = model.predict(arr)[0]
    prob = model.predict_proba(arr)[0][1]
    return pred, prob
