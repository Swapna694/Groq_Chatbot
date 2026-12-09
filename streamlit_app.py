
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# Page title
st.title("🤖 Groq AI Chatbot")
st.caption("Powered by Groq and LLM")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Give simple and clear answers."
        }
    ]

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Give simple and clear answers."
        }
    ]
    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate streaming response
    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        full_response = ""

        try:

            stream = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=st.session_state.messages,
                stream=True
            )

            for chunk in stream:

                content = chunk.choices[0].delta.content

                if content:
                    full_response += content

                    response_placeholder.markdown(
                        full_response + "▌"
                    )

            response_placeholder.markdown(full_response)

            # Store assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response
            })

        except Exception as e:

            st.error(f"Error: {e}")

            # Remove unanswered user message
            st.session_state.messages.pop()
