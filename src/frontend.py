import streamlit as st
import requests

# 1. Setup the Page
st.set_page_config(page_title="Sales Forecaster", page_icon="📈", layout="centered")
st.title("📈 AI Sales Forecasting Dashboard")
st.write("Adjust the parameters below to get a real-time XGBoost sales prediction.")

# 2. Create Layout Columns for the Input Form
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Calendar Data")
    # Streamlit makes dropdowns and sliders incredibly easy
    day_of_week = st.selectbox("Day of Week", options=[0, 1, 2, 3, 4, 5, 6], format_func=lambda x: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][x])
    month = st.slider("Month", 1, 12, 12)
    is_holiday = st.radio("Is it a US Holiday?", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

with col2:
    st.subheader("📊 Sales History")
    # Number inputs for our lag and rolling features
    lag_1 = st.number_input("Sales 1 Day Ago ($)", value=8500000.0, step=100000.0)
    lag_7 = st.number_input("Sales 7 Days Ago ($)", value=8450000.0, step=100000.0)
    lag_30 = st.number_input("Sales 30 Days Ago ($)", value=8200000.0, step=100000.0)
    rolling_mean = st.number_input("7-Day Rolling Mean ($)", value=8400000.0, step=100000.0)
    rolling_std = st.number_input("7-Day Rolling Std Dev", value=55000.0, step=1000.0)

st.divider()

# 3. The "Predict" Button
if st.button("🚀 Predict Tomorrow's Sales", use_container_width=True):
    
    # Package the inputs into a dictionary
    payload = {
        "DayOfWeek": day_of_week,
        "Month": month,
        "IsHoliday": is_holiday,
        "Lag_1": lag_1,
        "Lag_7": lag_7,
        "Lag_30": lag_30,
        "Rolling_Mean_7": rolling_mean,
        "Rolling_Std_7": rolling_std
    }

    # Send the data to your FastAPI backend
    try:
        # We are "POSTing" data to your local server
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        
        if response.status_code == 200:
            prediction = response.json()["predicted_sales"]
            st.success(f"### 🎯 Predicted Sales: **${prediction:,.2f}**")
            st.balloons() # A fun little animation for success!
        else:
            st.error("Backend error. Check your FastAPI terminal.")
            
    except requests.exceptions.ConnectionError:
        st.error("🚨 Could not connect to the backend! Is your FastAPI server still running in the other terminal?")
        