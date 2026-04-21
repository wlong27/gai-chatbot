from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import build_itinerary, format_day_plan

itinerary_agent = LlmAgent(
    name="ItineraryAgent",
    model="gemini-2.0-flash",
    description=(
        "Specializes in creating complete day-by-day travel itineraries. "
        "Use this agent to compile accommodation, transport, and food information "
        "into a structured, actionable trip plan."
    ),
    instruction=(
        "You are a master travel itinerary planner. Build a detailed day-by-day itinerary "
        "using the destination, trip duration, and any accommodation, transport, and food "
        "information gathered earlier in this conversation. "
        "Use build_itinerary to generate the structured plan, then use format_day_plan "
        "to produce a readable markdown summary for each day. "
        "End with a total estimated cost and any practical travel tips."
    ),
    tools=[
        FunctionTool(build_itinerary),
        FunctionTool(format_day_plan),
    ],
    output_key="itinerary_results",
)
