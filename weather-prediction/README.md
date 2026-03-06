# Weather Prediction MCP

A Model Context Protocol (MCP) server for weather forecasting in the US, along with a Streamlit chatbot UI that uses Anthropic Claude to interface with the weather tools.

## Features

- **Geocoding Tool**: Convert US city and state names to latitude/longitude coordinates using API-Ninjas.
- **Weather Forecast Tool**: Fetch current weather forecast from the National Weather Service (NWS) API.
- **Chatbot UI**: Streamlit-based chat interface powered by Anthropic Claude with tool calling for natural language weather queries.
- **Agentic Loop**: Implements proper tool use flow with automatic tool execution and result display.

## Setup

1. Clone or navigate to the `weather-prediction` directory.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set up environment variables in `.env`:
   - `API_NINJAS_KEY`: Your API-Ninjas API key (provided in .env).
   - `ANTHROPIC_API_KEY`: Your Anthropic API key.

## Usage

### Running the MCP Server

To run the MCP server (for use with MCP-compatible clients like Claude Desktop):

```
python mcp_server.py
```

The server exposes two tools: `get_coordinates_tool` and `get_weather_forecast_tool`.

### Running the Chatbot UI

To run the Streamlit chatbot UI:

```
streamlit run chatbot_ui.py
```

Open the provided URL in your browser. Type queries like "What's the weather in New York, NY?" and the chatbot will use the tools to fetch and display the forecast.

### Example Conversation

```
User: What's the weather in NYC?

Assistant: Let me get the coordinates for New York City first. [Tool call: get_coordinates]

🔧 Tool Result: Coordinates: lat=40.7127281, lon=-74.0060152

Assistant: Now let me get the weather forecast for those coordinates. [Tool call: get_weather_forecast]

🔧 Tool Result: This Afternoon: Cloudy, with a high near 44. Northeast wind around 9 mph.

Assistant: Here's the current weather in New York City, NY:

☁️ Cloudy, with a high near 44°F
💨 Northeast wind around 9 mph
Looks like a chilly, overcast day! You might want to grab a jacket if you're heading out. Is there anything else you'd like to know?
```

Tool results are displayed in blue info boxes with a wrench icon to distinguish them from user messages.

## API Details

- **Geocoding**: Uses https://api.api-ninjas.com/v1/geocoding
- **Weather**: Uses https://api.weather.gov (NWS API)

Note: Currently limited to US locations.

## Project Structure

- `requirements.txt`: Python dependencies.
- `.env`: Environment variables (API keys).
- `weather_tools.py`: Shared utility functions for geocoding and weather fetching.
- `mcp_server.py`: FastMCP server implementation.
- `chatbot_ui.py`: Streamlit chatbot UI.
- `README.md`: This file.