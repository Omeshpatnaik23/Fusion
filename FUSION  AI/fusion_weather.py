import requests
import json
import os
from datetime import datetime

# Weather API settings
WEATHER_API_KEY_FILE = "weather_api_key.txt"
DEFAULT_CITY = "New York"

def get_api_key():
    """Get the weather API key from file"""
    if os.path.exists(WEATHER_API_KEY_FILE):
        with open(WEATHER_API_KEY_FILE, 'r') as f:
            return f.read().strip()
    return None

def save_api_key(api_key):
    """Save the weather API key to file"""
    with open(WEATHER_API_KEY_FILE, 'w') as f:
        f.write(api_key)
    return "Weather API key saved successfully."

def get_weather(city=DEFAULT_CITY):
    """Get current weather for a city
    
    Args:
        city: City name
    
    Returns:
        Weather information string
    """
    api_key = get_api_key()
    
    if not api_key:
        return "Weather API key not found. Please set your API key first by saying 'set weather API key'."
    
    try:
        # Make API request to OpenWeatherMap
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code != 200:
            return f"Error getting weather: {response.json().get('message', 'Unknown error')}"
        
        # Parse response
        data = response.json()
        
        # Extract weather information
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        wind_speed = data['wind']['speed']
        
        # Format response
        result = f"Current weather in {city}:\n"
        result += f"Temperature: {temp}°C (feels like {feels_like}°C)\n"
        result += f"Condition: {description.capitalize()}\n"
        result += f"Humidity: {humidity}%\n"
        result += f"Wind speed: {wind_speed} m/s"
        
        return result
    except Exception as e:
        return f"Failed to get weather information: {str(e)}"

def get_forecast(city=DEFAULT_CITY, days=5):
    """Get weather forecast for a city
    
    Args:
        city: City name
        days: Number of days (max 5)
    
    Returns:
        Forecast information string
    """
    api_key = get_api_key()
    
    if not api_key:
        return "Weather API key not found. Please set your API key first by saying 'set weather API key'."
    
    try:
        # Make API request to OpenWeatherMap
        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code != 200:
            return f"Error getting forecast: {response.json().get('message', 'Unknown error')}"
        
        # Parse response
        data = response.json()
        
        # Extract forecast information (every 24 hours)
        forecasts = []
        current_date = None
        
        for item in data['list']:
            forecast_date = datetime.fromtimestamp(item['dt']).strftime("%Y-%m-%d")
            
            # Only take one forecast per day
            if forecast_date != current_date:
                current_date = forecast_date
                
                day_name = datetime.fromtimestamp(item['dt']).strftime("%A")
                temp = item['main']['temp']
                description = item['weather'][0]['description']
                
                forecasts.append({
                    "day": day_name,
                    "temp": temp,
                    "description": description
                })
                
                # Limit to requested number of days
                if len(forecasts) >= days:
                    break
        
        # Format response
        result = f"Weather forecast for {city}:\n\n"
        
        for forecast in forecasts:
            result += f"{forecast['day']}: {forecast['temp']}°C, {forecast['description'].capitalize()}\n"
        
        return result
    except Exception as e:
        return f"Failed to get forecast information: {str(e)}"