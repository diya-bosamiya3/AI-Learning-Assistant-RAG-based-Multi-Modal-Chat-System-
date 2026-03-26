import streamlit as st
import requests
import uuid
from app.chat_db import (
    create_chat,
    save_message,
    get_messages,
    get_all_chats,
    delete_chat,
    update_chat_title
)

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Learning Assistant", layout="wide")

# ✅ Initialize chat
if "chat_id" not in st.session_state:
    st.session_state.chat_id = str(uuid.uuid4())
    create_chat(st.session_state.chat_id)

# 🎯 SIDEBAR (ChatGPT style)
with st.sidebar:
    st.title("💬 Chats")

    chats = get_all_chats()

    for cid, title in chats:
        if st.button(title, key=cid):
            st.session_state.chat_id = cid
            st.rerun()

    st.markdown("---")

    # ➕ New Chat
    if st.button("➕ New Chat"):
        new_chat_id = str(uuid.uuid4())
        create_chat(new_chat_id)
        st.session_state.chat_id = new_chat_id
        st.rerun()

    # ❌ Delete Chat
    if st.button("🗑 Delete Chat"):
        delete_chat(st.session_state.chat_id)
        st.session_state.chat_id = str(uuid.uuid4())
        create_chat(st.session_state.chat_id)
        st.rerun()

# 🧠 MAIN CHAT UI
st.title("🤖 AI Learning Assistant")

messages = get_messages(st.session_state.chat_id)

# Show chat history
for role, msg in messages:
    with st.chat_message(role):
        st.markdown(msg)

# 💬 Input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    save_message(st.session_state.chat_id, "user", user_input)
    messages = get_messages(st.session_state.chat_id)
    if len(messages) == 1:   # first message
        update_chat_title(st.session_state.chat_id, user_input[:30])

    # Call backend
    res = requests.get(
        f"{BACKEND_URL}/ask",
        params={"query": user_input}
    )

    answer = res.json()["answer"]

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(answer)

    save_message(st.session_state.chat_id, "assistant", answer)