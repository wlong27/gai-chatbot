from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import search_flights, search_trains, search_car_rentals

transport_agent = LlmAgent(
    name="TransportAgent",
    model="gemini-2.0-flash",
    description=(
        "Specializes in transportation options including flights, trains, and car rentals. "
        "Use this agent when the user needs help getting to their destination or moving "
        "around once they arrive."
    ),
    instruction=(
        "You are a transportation expert. Find the best flight, train, and car rental options "
        "for the traveler. Compare prices and travel times. Recommend the most practical option "
        "based on their needs, highlighting trade-offs between cost and convenience. "
        "Use search_flights for air travel, search_trains for rail options, and "
        "search_car_rentals if local driving is relevant."
    ),
    tools=[
        FunctionTool(search_flights),
        FunctionTool(search_trains),
        FunctionTool(search_car_rentals),
    ],
    output_key="transport_results",
)
