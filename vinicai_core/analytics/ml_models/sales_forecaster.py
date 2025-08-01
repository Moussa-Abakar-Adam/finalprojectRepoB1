import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

def train_sales_model(csv_path='sales_data.csv'):
    # Load historical data
    data = pd.read_csv(csv_path)
    
    # Feature engineering
    data['year'] = pd.to_datetime(data['date']).dt.year
    data['month'] = pd.to_datetime(data['date']).dt.month
    data['quarter'] = pd.to_datetime(data['date']).dt.quarter
    
    # Prepare features
    X = data[['year', 'month', 'quarter', 'price', 'marketing_spend']]
    y = data['units_sold']
    
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)
    
    # Save model
    joblib.dump(model, 'sales_forecast_model.joblib')
    return model.score(X_test, y_test)

# To train: call train_sales_model() with your data