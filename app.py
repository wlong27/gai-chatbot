import asyncio
import streamlit as st
from dotenv import load_dotenv
from agents import planner_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

load_dotenv()

APP_NAME = "gai-chatbot"
USER_ID = "user"


@st.cache_resource
def get_runner():
    svc = InMemorySessionService()
    r = Runner(agent=planner_agent, app_name=APP_NAME, session_service=svc)
    return svc, r


session_service, runner = get_runner()

st.title("✈️ AI Travel Planner")

if "session_id" not in st.session_state:
    session = asyncio.run(session_service.create_session(app_name=APP_NAME, user_id=USER_ID))
    st.session_state.session_id = session.id

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

AGENT_STATUS_MESSAGES = {
    "AccommodationAgent": "🏨 Finding accommodation options...",
    "TransportAgent": "✈️ Searching flights & transport...",
    "FoodAgent": "🍽️ Discovering local restaurants...",
    "ItineraryAgent": "📅 Building your day-by-day itinerary...",
    "PlannerAgent": "🗺️ Coordinating your travel plan...",
}

EXAMPLE_PROMPTS = [
    "Plan a 5-day trip to Tokyo in October",
    "Find hotels in Paris under $150/night",
    "Best restaurants in Barcelona",
    "Flights from New York to Rome in July",
]


async def _run(prompt: str, status=None) -> str:
    content = types.Content(role="user", parts=[types.Part(text=prompt)])
    seen_agents = set()
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=st.session_state.session_id,
        new_message=content,
    ):
        if status is not None:
            author = getattr(event, "author", None)
            if author and author not in seen_agents:
                seen_agents.add(author)
                msg = AGENT_STATUS_MESSAGES.get(author, "Working on your request...")
                status.write(msg)
        if event.is_final_response():
            return event.content.parts[0].text
    return ""


def generate_response(prompt: str, status=None) -> str:
    return asyncio.run(_run(prompt, status))


# Consume any pending prompt from example button clicks before rendering UI
pending = st.session_state.pending_prompt
if pending:
    st.session_state.pending_prompt = None

# Render existing messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Empty state — only shown when no conversation has started and no prompt is queued
if not st.session_state.messages and not pending:
    st.markdown("### Where would you like to go? 🌍")
    st.markdown(
        "I can help you plan your entire trip — accommodation, flights, food, "
        "and a full day-by-day itinerary. Try one of these to get started:"
    )
    cols = st.columns(2)
    for i, example in enumerate(EXAMPLE_PROMPTS):
        if cols[i % 2].button(example, use_container_width=True):
            st.session_state.pending_prompt = example
            st.rerun()

typed = st.chat_input("E.g. Plan a 7-day trip to Bali in June…")
prompt = pending or typed

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.status("Planning your trip...", expanded=True) as status:
            response = generate_response(prompt, status)
            status.update(label="Done!", state="complete", expanded=False)
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
