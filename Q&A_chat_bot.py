import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini API
genai.configure(api_key=gemini_key)

model = genai.GenerativeModel('gemini-2.0-flash')
chat = model.start_chat(history=[])

def gemini_ai_response(question):
    response=chat.send_message(question,stream=True)
    return response
##initialize our streamlit app

st.set_page_config(page_title="Q&A With Gemini Ai")

st.header("Gemini LLM Application")

# Initialize session state for chat history if it doesn't exist
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Input field and submit button
input = st.text_input("Ask your query:")
submit = st.button("Submit")

# Handle user input and get model response
if submit and input:
    response = gemini_ai_response(input)  

    # Store user query
    st.session_state.chat_history.append(("You", input))

    st.subheader("The Response is")
    for chunk in response:
        st.write(chunk.text)
        st.session_state.chat_history.append(("AI Bot", chunk.text))

# Display chat history
st.subheader("The Chat History is")
for role, text in st.session_state.chat_history:
    st.write(f"**{role}**: {text}")
    

# Button to clear chat history
if st.button("Clear Chat History"):
    st.session_state.chat_history = []
    st.success("Chat history cleared!")




