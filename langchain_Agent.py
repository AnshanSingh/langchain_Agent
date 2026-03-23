from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
import os
import requests

# Load env
load_dotenv()

# Tools
search_tool = DuckDuckGoSearchRun()

@tool
def get_weather_data(city: str) -> str:
    """Fetch current weather data for a city"""
    
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"https://api.weatherstack.com/current?access_key={api_key}&query={city}"

    response = requests.get(url)
    return response.json()

# LLM
llm = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.2",  
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_KEY"),
    temperature=0.7,
    max_new_tokens=200
)

response = llm.invoke("What is recursion?")
print("AI:",response)

print(get_weather_data("Delhi"))