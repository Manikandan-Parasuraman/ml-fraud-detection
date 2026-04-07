# 🚀 ml-fraud-detection — Real-Time Fraud Detection API (XGBoost + SHAP + UI + Docker)

**Tagline:** Production-ready, explainable fraud detection system with high-accuracy XGBoost, SHAP insights, and a live demo UI.

**Short Description (for GitHub):**
High-accuracy, real-time fraud detection system built with XGBoost and enhanced with SHAP explainability. Exposes a FastAPI endpoint for instant predictions, includes a lightweight demo UI with sample inputs, and supports Docker for easy deployment.

## Features
- Real dataset (Kaggle Credit Card Fraud)
- XGBoost model (high accuracy)
- SHAP explainability (top features)
- Simple frontend (GitHub Pages ready)
- Sample test input included
- Docker support

---

## Setup
```bash
git clone <repo>
cd fraud-detection-api
pip install -r requirements.txt
```

## Dataset Setup (Handled via Docker)

1. Download dataset from Kaggle:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

2. Place `creditcard.csv` in project root

3. Docker will automatically:
- Train model (if not present)
- Save model in `/model`
- Start API

Note: Dataset is not auto-downloaded due to Kaggle auth restrictions.

---

## Train Model
```bash
python train.py
```

## Run API
```bash
uvicorn app.main:app --reload
```

## Frontend
Open:
frontend/index.html

---

## Docker Compose (Recommended)

```bash
docker-compose up --build
```

### Services:
- Frontend → http://localhost:3000
- Backend API → http://localhost:8000

### What happens automatically:
1. Checks if model exists
2. If not → runs training (`train.py`)
3. Starts FastAPI server

---
```

---

## Sample Input (Detailed Explanation)

### Input Format:
```json
{
  "features": [ ... 30 numerical values ... ]
}
```

### What are these features?
The dataset uses **PCA-transformed features**:

- V1 to V28 → anonymized transaction features
- Time → transaction time
- Amount → transaction amount

In this project, we simplified to:
- `features[0] → V1`
- `features[1] → V2`
- ...
- `features[29] → V30`

### Important Notes:
- Values can be **positive or negative**
- They are **normalized / transformed**, not raw values
- Order of features **must be maintained**

### Example Breakdown:
```json
{
  "features": [0.1, -1.2, 0.3, ...]
}
```

| Index | Feature | Meaning |
|------|--------|--------|
| 0 | V1 | PCA feature 1 |
| 1 | V2 | PCA feature 2 |
| ... | ... | ... |
| 29 | V30 | PCA feature 30 |

### How to test easily?
- Click **"Load Sample"** in UI
- Modify values slightly
- Click **"Predict"**

### Pro Tip:
- Large deviations → higher fraud probability
- SHAP output shows **which features influenced decision**

---

## Real Test Examples

### Normal Transaction (Non-Fraud)
```json
{
  "features": [0.02, -0.15, 0.1, 0.05, 0.2, -0.1, 0.08, 0.03, -0.04, 0.09, 0.01, -0.02, 0.02, 0.04, -0.03, 0.05, 0.02, -0.01, 0.03, 0.02, 0.01, -0.01, 0.02, 0.03, -0.02, 0.04, 0.01, -0.01, 0.02, 0.03]
}
```

### Expected Output
```json
{
  "fraud": false,
  "confidence": 0.05,
  "top_features": {
    "V14": -0.12,
    "V10": 0.08,
    "V4": 0.05
  }
}
```

---

### Fraud Transaction (High Risk Pattern)
```json
{
  "features": [2.5, -3.2, 1.8, 2.1, -2.5, 1.9, -3.1, 2.2, -1.7, 3.0, -2.4, 2.1, -1.9, 2.8, -3.3, 2.5, -2.2, 3.1, -1.8, 2.4, -2.0, 1.7, -1.5, 2.2, -2.3, 2.6, -1.9, 2.0, -2.1, 3.2]
}
```

### Expected Output
```json
{
  "fraud": true,
  "confidence": 0.92,
  "top_features": {
    "V14": 2.8,
    "V10": 3.0,
    "V12": 2.1
  }
}
```

---

## SHAP Explainability (How to Interpret)

- Positive values → push prediction toward **fraud**
- Negative values → push prediction toward **non-fraud**
- Top features = strongest influence on decision

---

## Processing Real Data (Batch Mode)

Yes — this system supports **real data processing using CSV upload**.

### Endpoint:
```
POST /predict-batch
```

### Input CSV (Valid Example)
Save this as `sample_upload.csv`:

```
V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29,V30
0.1,-1.2,0.3,0.5,1.2,-0.7,0.8,0.2,-0.3,0.9,0.1,-0.4,0.2,0.7,-1.1,0.6,0.3,-0.8,0.4,0.2,0.1,-0.2,0.3,0.5,-0.6,0.7,0.2,-0.1,0.4,0.9
2.5,-3.2,1.8,2.1,-2.5,1.9,-3.1,2.2,-1.7,3.0,-2.4,2.1,-1.9,2.8,-3.3,2.5,-2.2,3.1,-1.8,2.4,-2.0,1.7,-1.5,2.2,-2.3,2.6,-1.9,2.0,-2.1,3.2
```

### Output:
- Returns a downloadable CSV file

Example:
```
fraud,confidence
false,0.05
true,0.92
```

### How to test:
- Open Swagger UI → `/docs`
- Use `/predict-batch`
- Upload CSV
- Download predictions file

### Why this is powerful:
- Real-world bulk processing
- Downloadable results (production style)
- Easy integration with pipelines

---

---

---

## Output
- fraud (true/false)
- confidence
- top_features (SHAP explainability)

---

## Why this project?
- Real-world fintech use case
- Explainable AI (rare in portfolios)
- Full stack (ML + API + UI + Docker)