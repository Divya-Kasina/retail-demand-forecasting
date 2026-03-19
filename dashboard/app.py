import streamlit as st
import requests

st.title("🛒 Retail Demand Forecast")

# Inputs
store = st.number_input("Store Number", min_value=1, value=1)
promotion = st.number_input("Promotion Count", min_value=0, value=0)
day = st.selectbox("Day of Week", list(range(7)))
month = st.selectbox("Month", list(range(1, 13)))
year = st.number_input("Year", value=2017)
weekend = st.selectbox("Is Weekend", [0, 1])
holiday = st.selectbox("Is Holiday", [0, 1])

# Initialize state
if "prediction" not in st.session_state:
    st.session_state.prediction = None

# Button
if st.button("Predict Sales"):
    data = {
        "store_nbr": store,
        "onpromotion": promotion,
        "day_of_week": day,
        "month": month,
        "year": year,
        "is_weekend": weekend,
        "is_holiday": holiday
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=data)
        result = response.json()
        st.session_state.prediction = result["predicted_sales"]
    except:
        st.error("⚠️ API not running")

# Display result ONLY ONCE
if st.session_state.prediction is not None:
    st.success(f"📈 Predicted Sales: {st.session_state.prediction}")
    st.line_chart([10, 20, 30, 25])