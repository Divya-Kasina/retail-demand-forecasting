from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# Load model + features
model = joblib.load(r"C:\Users\d04iv\OneDrive\Desktop\retail\models\model.pkl")
features = joblib.load(r"C:\Users\d04iv\OneDrive\Desktop\retail\models\features.pkl")

@app.get("/")
def home():
    return {"message": "Retail Demand Forecast API"}

@app.post("/predict")
def predict(data: dict):
    try:
        df = pd.DataFrame([data])
        df = df.reindex(columns=features, fill_value=0)
        pred = model.predict(df)
        return {"predicted_sales": float(pred[0])}
    except Exception as e:
        return {"error": str(e)}
    return {"predicted_sales": float(prediction[0])}