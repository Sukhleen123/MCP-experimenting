import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_NINJAS_KEY = os.getenv("API_NINJAS_KEY")
if not API_NINJAS_KEY:
    raise ValueError("API_NINJAS_KEY not set in .env")

def get_coordinates(city: str, state: str) -> dict:
    """
    Get latitude and longitude for a US city and state.

    Args:
        city: The city name
        state: The state name (e.g., 'NY', 'California')

    Returns:
        Dict with latitude and longitude, or error message
    """
    url = f"https://api.api-ninjas.com/v1/geocoding?city={city}&state={state}&country=US"
    headers = {"X-Api-Key": API_NINJAS_KEY}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return {"error": f"Error: {response.status_code} - {response.text}"}
    data = response.json()
    if not data:
        return {"error": "No coordinates found for the given city and state."}
    # Assume first result
    lat = data[0]["latitude"]
    lon = data[0]["longitude"]
    return {"latitude": lat, "longitude": lon}

def get_weather_forecast(latitude: float, longitude: float) -> str:
    """
    Get the current weather forecast for given coordinates using NWS API.

    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location

    Returns:
        String description of the current weather forecast
    """
    points_url = f"https://api.weather.gov/points/{latitude},{longitude}"
    response = requests.get(points_url)
    if response.status_code != 200:
        return f"Error fetching points: {response.status_code} - {response.text}"
    points_data = response.json()
    forecast_url = points_data["properties"]["forecast"]
    forecast_response = requests.get(forecast_url)
    if forecast_response.status_code != 200:
        return f"Error fetching forecast: {forecast_response.status_code} - {forecast_response.text}"
    forecast_data = forecast_response.json()
    periods = forecast_data["properties"]["periods"]
    if not periods:
        return "No forecast data available."
    # Return the first (current) period
    current = periods[0]
    return f"{current['name']}: {current['detailedForecast']}"