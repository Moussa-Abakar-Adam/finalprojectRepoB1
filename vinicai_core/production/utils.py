import numpy as np
from sklearn.ensemble import IsolationForest

import requests
from django.conf import settings
from .models import Vineyard

def get_weather_forecast(vineyard_id):
    vineyard = Vineyard.objects.get(id=vineyard_id)
    
    # Use OpenWeatherMap API (example)
    api_key = settings.WEATHER_API_KEY
    base_url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        'lat': vineyard.latitude,
        'lon': vineyard.longitude,
        'appid': api_key,
        'units': 'metric'
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Weather API error: {e}")
        return None

def calculate_harvest_window(weather_data, current_brix, target_brix):
    """Calculate optimal harvest window based on weather and grape maturity"""
    # Simplified algorithm - in practice this would be more sophisticated
    days = 0
    for forecast in weather_data['list']:
        temp = forecast['main']['temp']
        humidity = forecast['main']['humidity']
        rain = forecast.get('rain', {}).get('3h', 0)
        
        # Calculate daily brix increase based on conditions
        temp_factor = max(0, min(1, (temp - 15) / 10))  # 15-25°C optimal
        humidity_factor = max(0, min(1, (80 - humidity) / 50))  # 30-80% optimal
        rain_factor = 1 - min(1, rain / 10)  # Reduce growth with rain
        
        daily_increase = 0.5 * temp_factor * humidity_factor * rain_factor
        current_brix += daily_increase
        days += 1
        
        if current_brix >= target_brix:
            return {
                'harvest_date': forecast['dt_txt'],
                'days_from_now': days,
                'predicted_brix': current_brix
            }
    
    return None

def detect_fermentation_anomaly(temperature, ph):
    """
    Enhanced anomaly detection with simple rules + machine learning
    """
    # Rule-based detection
    if temperature < 15:
        return "CRITICAL: Temperature too low for fermentation"
    elif temperature > 35:
        return "CRITICAL: Temperature too high - risk of stuck fermentation"
    elif ph < 3.0:
        return "WARNING: Acidity too high - check measurements"
    elif ph > 4.0:
        return "WARNING: Acidity too low - check measurements"
    
    # ML-based detection (requires historical data)
    # We'll implement this later when we have data
    return None

def train_anomaly_model():
    """
    Train isolation forest model for anomaly detection
    Requires historical fermentation readings
    """
    # Placeholder - will implement when we have data
    model = IsolationForest(contamination=0.05, random_state=42)
    return model