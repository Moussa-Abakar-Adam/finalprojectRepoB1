import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os
from datetime import datetime, timedelta

# Create directory for models if it doesn't exist
MODELS_DIR = 'analytics/models'
os.makedirs(MODELS_DIR, exist_ok=True)

def train_sales_forecast_model(data_path):
    """Train sales forecasting model and save to file"""
    # Load and preprocess data
    df = pd.read_csv(data_path)
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['quarter'] = df['date'].dt.quarter
    df['day_of_week'] = df['date'].dt.dayofweek
    
    # Feature engineering
    df['prev_month_sales'] = df.groupby('product_id')['units_sold'].shift(1)
    df['rolling_avg'] = df.groupby('product_id')['units_sold'].transform(
        lambda x: x.rolling(window=3, min_periods=1).mean()
    )
    
    # Prepare data
    features = ['year', 'month', 'quarter', 'day_of_week', 'price', 
                'marketing_spend', 'prev_month_sales', 'rolling_avg']
    df = df.dropna(subset=features)
    
    X = df[features]
    y = df['units_sold']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    
    # Save model
    model_path = os.path.join(MODELS_DIR, 'sales_forecast_model.joblib')
    joblib.dump(model, model_path)
    
    return mae

def train_inventory_prediction_model(data_path):
    """Train inventory prediction model and save to file"""
    df = pd.read_csv(data_path)
    
    # Feature engineering
    df['day_of_week'] = pd.to_datetime(df['date']).dt.dayofweek
    df['month'] = pd.to_datetime(df['date']).dt.month
    df['prev_usage'] = df.groupby('material_id')['usage'].shift(1)
    df['rolling_avg_usage'] = df.groupby('material_id')['usage'].transform(
        lambda x: x.rolling(window=7, min_periods=1).mean()
    )
    
    # Prepare data
    features = ['material_id', 'month', 'day_of_week', 'prev_usage', 'rolling_avg_usage']
    df = df.dropna(subset=features)
    
    X = df[features]
    y = df['usage']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = GradientBoostingRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    
    # Save model
    model_path = os.path.join(MODELS_DIR, 'inventory_prediction_model.joblib')
    joblib.dump(model, model_path)
    
    return mae

def predict_sales(product_id, periods=6):
    """Predict sales for a product"""
    try:
        model_path = os.path.join(MODELS_DIR, 'sales_forecast_model.joblib')
        model = joblib.load(model_path)
    except FileNotFoundError:
        return {"error": "Model not trained yet"}
    
    # Generate future dates
    today = datetime.today()
    future_dates = [today + timedelta(days=30*i) for i in range(1, periods+1)]
    
    # Create feature DataFrame
    predictions = []
    for date in future_dates:
        features = {
            'year': date.year,
            'month': date.month,
            'quarter': (date.month-1)//3 + 1,
            'day_of_week': date.weekday(),
            'price': 25.99,  # Current price
            'marketing_spend': 5000,  # Planned spend
            'prev_month_sales': 150,  # Last month's sales
            'rolling_avg': 145  # 3-month average
        }
        
        # Convert to DataFrame for prediction
        df = pd.DataFrame([features])
        prediction = model.predict(df)[0]
        
        predictions.append({
            'date': date.strftime('%Y-%m-%d'),
            'predicted_sales': max(0, round(prediction))
        })
    
    return predictions

def predict_inventory_needs(material_id, forecast_period=30):
    """Predict inventory needs for a material"""
    try:
        model_path = os.path.join(MODELS_DIR, 'inventory_prediction_model.joblib')
        model = joblib.load(model_path)
    except FileNotFoundError:
        return {"error": "Model not trained yet"}
    
    # Generate predictions for next period
    # In a real implementation, this would use historical data
    features = {
        'material_id': material_id,
        'month': datetime.today().month,
        'day_of_week': datetime.today().weekday(),
        'prev_usage': 25,  # Yesterday's usage
        'rolling_avg_usage': 24.5  # 7-day average
    }
    
    df = pd.DataFrame([features])
    daily_usage = model.predict(df)[0]
    
    # Calculate needs
    total_needed = daily_usage * forecast_period
    
    return {
        'material_id': material_id,
        'predicted_daily_usage': daily_usage,
        'forecast_period': forecast_period,
        'total_units_needed': total_needed
    }