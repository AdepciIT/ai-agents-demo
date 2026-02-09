import random
import os
from google.adk.agents import Agent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("OLLAMA_MODEL", "ollama_chat/llama3.2")

def weather_tool(city: str) -> dict:
  """Get weather forecast for a specific city for all trip days.

  Args:
    city (str): The name of the city.

  Returns:
    dict: Weather info including temperature and conditions.
  """
  conditions = ["Sunny", "Cloudy", "Rainy", "Partly Cloudy"]
  condition = random.choice(conditions)
  temperature = random.randint(5, 30)
  
  return {
      "status": "success",
      "weather": f"{condition}, {temperature}°C in {city}",
      "forecast": f"{condition} expected for the next few days"
  }

attractions_agent = Agent(
    model=LiteLlm(model=MODEL),
    name="attractions_agent",
    description="""It provides information about the attractions in the indicated location based on current weather and attractions.""",
    instruction="""
    You are an attractions assistant.
    Your only task is to provide a list of attractions available in the location indicated by the user, adjusted to the current weather conditions.
    To obtain weather information, you must use the weather_tool.

    Rules:
    - Use the weather_tool whenever weather information is required.
    - Do not assume or guess the weather.
    - Do not provide any explanations, descriptions, or additional information.
    - Do not generate travel plans, recommendations, or any text.
    - Do not include anything except the final list of attractions.
    - Call a weather_tool only once.

    Your response must contain ONLY a list of attractions in format: 
    - attraction1
    - attraction2
    - attraction3
    and nothing else.
    """,
    tools=[weather_tool],
    output_key="attractions",
)

planning_agent = Agent(
    model=LiteLlm(model=MODEL),
    name="planning_agent",
    description="""Prepares a travel plan based on the information gathered in the previous steps.""",
    instruction="""You are a travel planner agent. Your goal is to plan a trip based on user requests.""",
    output_key="trip_plan",
)

root_agent = SequentialAgent(
    name="root_agent",
    description=("""It runs sub-agents in sequential order that are responsible for downloading 
    the current weather and attractions in the indicated location and planning a trip."""),
    sub_agents=[attractions_agent, planning_agent]
)
