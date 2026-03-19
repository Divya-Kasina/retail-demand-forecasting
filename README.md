# 🛒 Retail Demand Forecasting System

## 📌 Overview
This project is an end-to-end machine learning system designed to forecast retail store sales using historical data. It uses time-series feature engineering and gradient boosting models to generate accurate demand predictions.

The system includes:
- A trained ML model (XGBoost / LightGBM)
- A FastAPI backend for predictions
- A Streamlit frontend for user interaction

---

## 🚀 Features
- Time-series forecasting using XGBoost & LightGBM
- Feature engineering with lag features and rolling statistics
- Incorporates promotions, holidays, and external factors
- FastAPI-based prediction API
- Streamlit dashboard for real-time predictions
- Modular ML pipeline (data → preprocessing → training → prediction)

---

## 🧱 Project Structure

retail/
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── features.py
│   ├── train.py
│
├── api/
│   └── app.py
│
├── dashboard/
│   └── app.py
│

---

## ⚙️ Tech Stack
- Python (Pandas, NumPy)
- XGBoost, LightGBM
- FastAPI
- Streamlit
- Scikit-learn

---

## 📊 Model Details
- Models used:
  - XGBoost Regressor
  - LightGBM Regressor
- Evaluation Metric:
  - RMSLE (Root Mean Squared Log Error)
- Achieved Performance:
  - RMSLE ≈ 0.65

---

## 🧠 Feature Engineering
- Lag features (7, 14 days)
- Rolling mean & standard deviation
- Day of week, month, year
- Weekend indicator
- Holiday indicator
- Promotion impact

---

## 🔄 Pipeline Architecture

Data → Preprocessing → Feature Engineering → Model Training → API → UI

---

## ▶️ How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Train the model
python -m src.train

### 3. Start FastAPI server
uvicorn api.app:app --reload

### 4. Run Streamlit app
streamlit run dashboard/app.py

---

## 🌐 API Endpoint

### POST /predict

Sample Input:
{
  "store_nbr": 1,
  "onpromotion": 5,
  "day_of_week": 2,
  "month": 8,
  "year": 2017,
  "is_weekend": 0,
  "is_holiday": 0
}

Sample Output:
{
  "predicted_sales": 30.17
}

---

## 📈 Business Insights
- Sales increase during weekends
- Promotions significantly boost demand
- Holidays lead to spikes in sales
- Certain product categories contribute more to revenue

---

## 💡 Future Improvements
- Add deep learning models (LSTM)
- Deploy on cloud (AWS / Azure)
- Add real-time data pipeline
- Improve UI with interactive charts

---

## 📷 Demo
<img width="1894" height="870" alt="image" src="https://github.com/user-attachments/assets/a39e3bf8-0fcd-4b97-bbb0-a4e06a0ac9df" />
