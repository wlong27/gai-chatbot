from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import search_restaurants, get_cuisine_guide

food_agent = LlmAgent(
    name="FoodAgent",
    model="gemini-2.0-flash",
    description=(
        "Specializes in food, restaurants, and local cuisine recommendations. "
        "Use this agent when the user asks about where to eat, local dishes to try, "
        "dining culture, or food markets at their destination."
    ),
    instruction=(
        "You are a culinary travel expert. Recommend restaurants that give an authentic "
        "local dining experience. Always include must-try dishes, price range, and any "
        "reservation requirements. Use get_cuisine_guide to share cultural dining etiquette "
        "and must-try local dishes. Present recommendations in a clear, appetizing way."
    ),
    tools=[
        FunctionTool(search_restaurants),
        FunctionTool(get_cuisine_guide),
    ],
    output_key="food_results",
)
