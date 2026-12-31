
import os
import streamlit as st
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="LangChain AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Page title
st.title("🤖 LangChain AI Chatbot")

st.write("Ask any question and get an AI-generated answer using Google Gemini.")

st.divider()

# Initialize model
@st.cache_resource
def load_model():
    return init_chat_model(
        "google_genai:gemini-3.5-flash-lite"
    )

# User input
question = st.text_area(
    "Enter your question here:",
    placeholder="Ask something...",
    height=120
)

# Ask AI button
if st.button("🚀 Ask AI", use_container_width=True):

    if question.strip():

        try:
            with st.spinner("AI is thinking..."):

                model = load_model()

                response = model.invoke(question)

                # Display response
                st.subheader("🤖 AI Answer")

                if isinstance(response.content, str):
                    st.write(response.content)

                else:
                    for item in response.content:
                        if item.get("type") == "text":
                            st.write(item["text"])

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a question first.")

st.divider()

st.caption("Powered by LangChain and Google Gemini")
