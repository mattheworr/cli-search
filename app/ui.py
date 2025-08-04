import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from search import get_results
from llm import generate_answer

st.set_page_config(page_title="Perplexity Clone", layout="centered")
st.title("Perplexity Clone")
st.caption("Ask a question and get real-time search results with AI summarization.")

# Initialize session history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input bar
query = st.chat_input("Enter your question: E.g., Why did the Roman Empire fall?")

if query:
    # Always perform a fresh search for every question
    results = get_results(query)

    if not results:
        st.error("No results found.")
    else:
        with st.spinner("Generating AI answer..."):
            context_history = st.session_state.chat_history[-3:]  # use last 3 turns as context
            output = generate_answer(query, results, history=context_history)

        st.session_state.chat_history.append((query, results, output))

# Display full chat history
for past_query, past_results, past_output in st.session_state.chat_history:
    with st.chat_message("user"):
        st.markdown(past_query)

    with st.chat_message("assistant"):
        st.markdown(past_output["answer"])

        st.markdown("**Sources:**")
        citation_list = [f"[{i}]({url})" for i, url in past_output["citations"].items()]
        st.markdown(" • ".join(citation_list), unsafe_allow_html=True)