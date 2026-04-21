# gai-chatbot
Simple chatbot built using Streamlit and Google ADK

## Summary

gai-chatbot is a lightweight conversational AI web app built with [Streamlit](https://streamlit.io/) and [Google ADK](https://google.github.io/adk-docs/). It provides an interactive chat interface in the browser, maintains session-based conversation history, and uses Google's Gemini models via the ADK runner to generate responses.

**Key features:**
- Browser-based chat UI powered by Streamlit
- Persistent conversation history within a session (managed by ADK's `InMemorySessionService`)
- "Thinking…" indicator while waiting for API responses
- Configurable via a `.env` file (no hard-coded secrets)

**Tech stack:** Python · Streamlit · Google ADK · python-dotenv

## How to run

0. Create virtual environment
    ```sh
    uv venv
    source .venv/bin/activate
    ```
1. Add your Google API key to a `.env` file:
    ```sh
    echo "GOOGLE_API_KEY=your-api-key-here" > .env
    ```

2. Install the required packages using uv:
    ```sh
    uv pip install streamlit google-adk python-dotenv
    ```

3. Run the Streamlit app:
    ```sh
    streamlit run app.py
    ```

4. Open your browser and go to `http://localhost:8501` to interact with the chatbot.
