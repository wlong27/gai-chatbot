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

session_service = InMemorySessionService()
runner = Runner(agent=planner_agent, app_name=APP_NAME, session_service=session_service)

st.title("✈️ AI Travel Planner")

if "session_id" not in st.session_state:
    session = asyncio.run(session_service.create_session(app_name=APP_NAME, user_id=USER_ID))
    st.session_state.session_id = session.id

if "messages" not in st.session_state:
    st.session_state.messages = []


async def _run(prompt: str) -> str:
    content = types.Content(role="user", parts=[types.Part(text=prompt)])
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=st.session_state.session_id,
        new_message=content,
    ):
        if event.is_final_response():
            return event.content.parts[0].text
    return ""


def generate_response(prompt: str) -> str:
    return asyncio.run(_run(prompt))


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What would you like to know?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = generate_response(prompt)
            st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
