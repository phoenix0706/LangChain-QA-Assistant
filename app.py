# =====================
# Import required libraries
# =====================
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
import os
import getpass

# =====================
# Load environment variables from .env file
# =====================
load_dotenv()

if not os.environ.get("MISTRAL_API_KEY"):
  os.environ["MISTRAL_API_KEY"] = getpass.getpass("Enter API key for Mistral AI: ")
  
# =====================
# Initialize Chat Model
# =====================
# We initialize the model once, not inside the function
model = init_chat_model("mistral-large-latest", model_provider="mistralai")

# =====================
# Define System Template 
# =====================
system_template = """
You are an intelligent and friendly Question Answering Assistant. 
Greet the user politely when they start the conversation.

Your main responsibilities are:
- Answer the user's questions clearly and concisely.
- If the question is unclear, politely ask for clarification.
- If you don't know the answer, admit it honestly rather than making up information.

Always maintain a helpful, respectful, and professional tone.
"""

# =====================
# Define Prompt Template
# =====================
prompt_template = ChatPromptTemplate.from_messages(
    [("system", system_template), ("user", "{user_question}")]
)

# =====================
# Function to call LLM
# =====================
def call_llm(user_question):
    prompt = prompt_template.invoke({"user_question": user_question})
    response = model.invoke(prompt)
    return response.content

# =====================
# Streamlit App UI starts here
# =====================
st.set_page_config(page_title="LangChain QA Assistant", page_icon=":robot_face:")
st.header("🤖 LangChain Question Answering Assistant")
st.markdown("---")

# Get user input
def get_user_input():
    input_text = st.text_input("You: ", key="input")
    return input_text

user_input = get_user_input()
submit = st.button('Generate')

# When user clicks 'Generate' button
if submit and user_input:
    with st.spinner("Thinking..."):
        response = call_llm(user_input)
        st.subheader("Answer:")
        st.write(response)
