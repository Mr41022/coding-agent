import streamlit as st

st.set_page_config(page_title="AI Coding Agent", page_icon="🤖")
st.title("AI Coding Agent")

question = st.text_input("Ask about a repository")
files_text = st.text_area("Paste repository file snippets")

if st.button("Ask") and question:
    st.info("This is a starter UI. The backend agent endpoint is available at /api/v1/agent.")
