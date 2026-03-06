import streamlit as st
import json
from anthropic import Anthropic
from weather_tools import get_coordinates, get_weather_forecast
import os
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

tools = [
    {
        "name": "get_coordinates",
        "description": "Get latitude and longitude for a US city and state.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city name"},
                "state": {"type": "string", "description": "The state name"}
            },
            "required": ["city", "state"]
        }
    },
    {
        "name": "get_weather_forecast",
        "description": "Get the current weather forecast for given coordinates.",
        "input_schema": {
            "type": "object",
            "properties": {
                "latitude": {"type": "number", "description": "Latitude"},
                "longitude": {"type": "number", "description": "Longitude"}
            },
            "required": ["latitude", "longitude"]
        }
    }
]

st.title("Weather Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages, but only text content for user and assistant
for message in st.session_state.messages:
    if message["role"] == "user":
        content = message["content"]
        if isinstance(content, list) and content and isinstance(content[0], dict) and content[0].get("type") == "tool_result":
            # This is a tool result message, display with info box
            for result in content:
                if result["type"] == "tool_result":
                    st.info(f"🔧 Tool Result: {result['content']}")
        else:
            # Normal user message
            with st.chat_message("user"):
                st.markdown(content)
    elif message["role"] == "assistant":
        content = message["content"]
        display_text = ""
        
        if isinstance(content, str):
            # Simple string content
            display_text = content
        elif isinstance(content, list):
            # List of content blocks (could be Anthropic objects or dicts)
            text_parts = []
            for part in content:
                if isinstance(part, dict):
                    # Dict format (tool_result, etc.)
                    if part.get("type") == "text":
                        text_parts.append(part["text"])
                    elif part.get("type") == "tool_result":
                        text_parts.append(f"[Tool result: {part['content']}]")
                else:
                    # Anthropic object
                    if hasattr(part, "type"):
                        if part.type == "text":
                            text_parts.append(part.text)
                        elif part.type == "tool_use":
                            text_parts.append(f"[Tool call: {part.name}]")
            display_text = " ".join(text_parts)
        
        if display_text:
            with st.chat_message("assistant"):
                st.markdown(display_text)

if prompt := st.chat_input("Ask about the weather..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Agentic loop - keep calling API until we get end_turn
        while True:
            response = client.messages.create(
                model="claude-opus-4-6",
                max_tokens=1024,
                messages=st.session_state.messages,
                tools=tools,
                tool_choice={"type": "auto"}
            )
            
            # Display any text in the response
            for block in response.content:
                if block.type == "text":
                    st.markdown(block.text)
            
            # Append assistant message to history
            st.session_state.messages.append({"role": "assistant", "content": response.content})
            
            # Check if Claude wants to use tools
            tool_calls = [block for block in response.content if block.type == "tool_use"]
            
            # If stop_reason is not tool_use or there are no tool calls, we're done
            if response.stop_reason != "tool_use" or not tool_calls:
                break
            
            # Execute tools
            tool_results = []
            for tool_call in tool_calls:
                function_name = tool_call.name
                args = tool_call.input
                
                if function_name == "get_coordinates":
                    result = get_coordinates(**args)
                    if "error" in result:
                        content = result["error"]
                    else:
                        content = f"Coordinates: lat={result['latitude']}, lon={result['longitude']}"
                elif function_name == "get_weather_forecast":
                    content = get_weather_forecast(**args)
                else:
                    content = "Unknown tool"
                
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_call.id,
                    "content": content
                })
            
            # Append tool results as user message and continue loop
            st.session_state.messages.append({"role": "user", "content": tool_results})