import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from app.search_pipeline.self_rag.pipeline import run_self_rag
# or use normal RAG:
# from app.search_pipeline.pipeline import run_query

st.set_page_config(page_title="HR Policy Assistant", page_icon="🏢")

st.title("🏢 HR Policy Assistant (Self-RAG)")

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- DISPLAY CHAT HISTORY ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- USER INPUT ----------------
if prompt := st.chat_input("Ask about HR policies..."):

    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Choose one:
                response = run_self_rag(prompt)
                # response = run_query(prompt)

                st.markdown(response)

            except Exception as e:
                response = f"❌ Error: {str(e)}"
                st.markdown(response)

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})