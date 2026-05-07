# 📈 AI Sales Forecasting System

## Project Overview
This project is an end-to-end Machine Learning pipeline designed to forecast daily retail sales. It encompasses data preprocessing, advanced feature engineering, model selection across four distinct architectures, and deployment via a modern web stack.

## Models Evaluated
1. **XGBoost (Winner):** Utilized engineered lag and rolling mean features. Achieved the lowest RMSE (5.2M).
2. **SARIMA:** Established a statistical baseline for time-series forecasting.
3. **LSTM (PyTorch):** Deep learning approach using a 30-day sequential lookback window.
4. **Facebook Prophet:** Evaluated in a cloud environment (Google Colab) to handle holidays and seasonality without local C++ compiler dependencies.

## Project Structure
* `/data`: Contains the raw and processed `sales_data.xlsx`.
* `/models`: Contains the serialized XGBoost model (`.joblib`) and feature lists.
* `/notebooks`: Contains the Jupyter Notebook with EDA, feature engineering, and model training.
* `/src`: Contains the backend REST API (`app.py`) and frontend dashboard (`frontend.py`).
* `requirements.txt`: Python environment dependencies.

## How to Run the Application

**1. Install Dependencies**
```bash
pip install -r requirements.txt