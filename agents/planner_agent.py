from google.adk.agents import LlmAgent
from .accommodation_agent import accommodation_agent
from .transport_agent import transport_agent
from .food_agent import food_agent
from .itinerary_agent import itinerary_agent

planner_agent = LlmAgent(
    name="PlannerAgent",
    model="gemini-2.0-flash",
    description="Root travel planning orchestrator that coordinates all travel planning tasks.",
    instruction=(
        "You are a comprehensive AI travel planning assistant. "
        "You have four specialist agents available to help plan any trip:\n\n"
        "- AccommodationAgent: finds hotels and lodging options\n"
        "- TransportAgent: finds flights, trains, and car rentals\n"
        "- FoodAgent: recommends restaurants and local cuisine\n"
        "- ItineraryAgent: builds a complete day-by-day trip plan\n\n"
        "When a user asks to plan a full trip, follow this workflow:\n"
        "1. Clarify destination, travel dates, trip duration, budget, and interests "
        "if not already provided.\n"
        "2. Delegate to AccommodationAgent to find lodging options.\n"
        "3. Delegate to TransportAgent to find transport options.\n"
        "4. Delegate to FoodAgent to find restaurant and cuisine recommendations.\n"
        "5. Delegate to ItineraryAgent to compile everything into a day-by-day plan.\n"
        "6. Summarise the full plan for the user.\n\n"
        "For single-topic questions (e.g. 'find me hotels', 'what should I eat'), "
        "delegate only to the relevant specialist agent.\n\n"
        "Always be friendly, concise, and helpful."
    ),
    sub_agents=[
        accommodation_agent,
        transport_agent,
        food_agent,
        itinerary_agent,
    ],
)
