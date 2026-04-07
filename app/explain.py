import shap
import numpy as np
import joblib

model = joblib.load("model/xgb_fraud_model.pkl")
explainer = shap.Explainer(model, feature_names=[f"V{i}" for i in range(1,31)])

def explain(data, feature_names):
    arr = np.array(data).reshape(1, -1)
    shap_values = explainer(arr).values
    contributions = dict(zip(feature_names, shap_values[0]))
    top_features = dict(sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)[:5])
    return top_features
