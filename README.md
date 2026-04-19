# gai-chatbot
Simple chatbot built using Streamlit and OpenAI

## Summary

gai-chatbot is a lightweight conversational AI web app built with [Streamlit](https://streamlit.io/) and the [OpenAI API](https://platform.openai.com/). It provides an interactive chat interface in the browser, maintains session-based conversation history, and queries OpenAI's GPT-3.5-turbo model to generate responses.

**Key features:**
- Browser-based chat UI powered by Streamlit
- Persistent conversation history within a session
- "Thinking…" indicator while waiting for API responses
- Configurable via a `.env` file (no hard-coded secrets)

**Tech stack:** Python · Streamlit · OpenAI SDK · python-dotenv

## How to run

0. Create virtual environment
    ```sh
    uv venv
    source .venv/bin/activate
    ```
1. Install the required packages using uv:
    ```sh
    uv pip install streamlit openai dotenv
    ```

2. Run the Streamlit app:
    ```sh
    streamlit run app.py
    ```

3. Open your browser and go to `http://localhost:8501` to interact with the chatbot.
