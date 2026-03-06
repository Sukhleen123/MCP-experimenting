import os
import requests
from fastmcp import FastMCP
from dotenv import load_dotenv
from weather_tools import get_coordinates, get_weather_forecast

load_dotenv()

mcp = FastMCP("Weather MCP")

@mcp.tool
def get_coordinates_tool(city: str, state: str) -> str:
    """
    Get latitude and longitude for a US city and state.

    Args:
        city: The city name
        state: The state name (e.g., 'NY', 'California')

    Returns:
        JSON string with latitude and longitude
    """
    result = get_coordinates(city, state)
    if "error" in result:
        return result["error"]
    return f'{{"latitude": {result["latitude"]}, "longitude": {result["longitude"]}}}'

@mcp.tool
def get_weather_forecast_tool(latitude: float, longitude: float) -> str:
    """
    Get the current weather forecast for given coordinates using NWS API.

    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location

    Returns:
        String description of the current weather forecast
    """
    return get_weather_forecast(latitude, longitude)

if __name__ == "__main__":
    mcp.run()