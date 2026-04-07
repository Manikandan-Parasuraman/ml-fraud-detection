import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from xgboost import XGBClassifier
import joblib

# Load Kaggle dataset (place creditcard.csv in project root)
import os

if os.path.exists("creditcard.csv"):
    df = pd.read_csv("creditcard.csv")
else:
    print("⚠️ creditcard.csv not found. Using synthetic data for demo...")
    from sklearn.datasets import make_classification
    X, y = make_classification(n_samples=5000, n_features=30, weights=[0.98])
    df = pd.DataFrame(X, columns=[f"V{i}" for i in range(1,31)])
    df["Class"] = y

X = df.drop(["Class"], axis=1)
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y)

model = XGBClassifier(n_estimators=200, max_depth=6, learning_rate=0.1)
model.fit(X_train, y_train)

preds = model.predict_proba(X_test)[:,1]
print("ROC-AUC:", roc_auc_score(y_test, preds))

joblib.dump(model, "model/xgb_fraud_model.pkl")