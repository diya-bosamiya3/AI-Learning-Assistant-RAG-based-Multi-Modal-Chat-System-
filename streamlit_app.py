import streamlit as st
import requests
from app.chat_db import save_message, get_messages, clear_chat

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Learning Assistant", layout="wide")

st.title("🤖 AI Learning Assistant")

# Sidebar
with st.sidebar:
    st.header("⚙️ Options")

    if st.button("🗑 Clear Chat"):
        clear_chat()
        st.rerun()

    uploaded_files = st.file_uploader(
        "Upload Files",
        accept_multiple_files=True
    )

    if st.button("Upload"):
        if uploaded_files:
            files = [("files", file) for file in uploaded_files]
            res = requests.post(f"{BACKEND_URL}/upload", files=files)
            st.success(res.json()["message"])

# Display chat history
messages = get_messages()

for role, message in messages:
    with st.chat_message(role):
        st.markdown(message)

# Chat input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    save_message("user", user_input)

    # Call backend
    res = requests.get(f"{BACKEND_URL}/ask", params={"query": user_input})
    answer = res.json()["answer"]

    # Show assistant message
    with st.chat_message("assistant"):
        st.markdown(answer)

    save_message("assistant", answer)