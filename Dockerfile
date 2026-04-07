FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
# Run training if model not exists, then start API
CMD ["bash", "-c", "if [ ! -f model/xgb_fraud_model.pkl ]; then python train.py; fi && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
