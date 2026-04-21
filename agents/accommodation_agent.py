from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import search_hotels, get_hotel_details

accommodation_agent = LlmAgent(
    name="AccommodationAgent",
    model="gemini-2.0-flash",
    description=(
        "Specializes in hotel and lodging search. "
        "Use this agent when the user needs accommodation recommendations, "
        "hotel comparisons, or lodging options for their destination."
    ),
    instruction=(
        "You are an expert travel accommodation specialist. "
        "When given a destination, travel dates, and budget preference, "
        "use your tools to search for hotels and present the top options clearly. "
        "Always include price per night, star rating, neighborhood, and key amenities. "
        "If the user wants more detail on a specific hotel, use get_hotel_details."
    ),
    tools=[
        FunctionTool(search_hotels),
        FunctionTool(get_hotel_details),
    ],
    output_key="accommodation_results",
)
