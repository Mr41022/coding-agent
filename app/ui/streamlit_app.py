import os

import requests
import streamlit as st

st.set_page_config(page_title="AI Coding Agent", page_icon="🤖", layout="wide")

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(135deg, #07111f 0%, #0f172a 100%);
        }
        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2rem;
        }
        .hero-card {
            background: rgba(15, 23, 42, 0.78);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 18px;
            padding: 1.2rem 1.3rem;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.22);
            margin-bottom: 0.75rem;
        }
        .response-card {
            background: rgba(2, 6, 23, 0.7);
            border: 1px solid rgba(96, 165, 250, 0.2);
            border-radius: 16px;
            padding: 1rem 1.1rem;
            margin-top: 0.7rem;
        }
        [data-testid="stSidebar"] {
            background: #020617;
        }
        .stTextInput > div > div > input,
        .stTextArea > div > textarea {
            border-radius: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "last_answer" not in st.session_state:
    st.session_state.last_answer = None
if "last_status" not in st.session_state:
    st.session_state.last_status = "idle"

st.markdown(
    """
    <div class="hero-card">
        <h1 style="margin-bottom:0.2rem;">🤖 AI Coding Agent</h1>
        <p style="margin-top:0.25rem; color:#cbd5e1; font-size:1.02rem;">
            Ask about a repository, inspect its context, and get a concise coding-focused response.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("A calm and tidy demo UI for repository Q&A and coding help")

API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:8000/api/v1").rstrip("/")
API_ROOT = API_BASE.rsplit("/api/v1", 1)[0]

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Backend", "FastAPI")
with col2:
    st.metric("Mode", "Ask • Patch • Chat")
with col3:
    st.metric("Status", "Ready")

with st.sidebar:
    st.header("Run the agent")
    st.caption("Send a repository question to the local backend")

    with st.form("agent_form"):
        repo_url = st.text_input(
            "Repository URL",
            value="",
            placeholder="https://github.com/owner/repo",
            help="Paste a public GitHub repository URL",
        )
        question = st.text_input(
            "Question",
            value="",
            placeholder="What does this repository do?",
            help="Ask about the codebase or repository purpose",
        )
        files_text = st.text_area(
            "Optional file context",
            value="",
            placeholder="Paste a few relevant file snippets here",
            height=120,
        )
        submitted = st.form_submit_button("Run agent", use_container_width=True)

    with st.expander("Quick examples"):
        st.write("• “What does this repository do?”")
        st.write("• “Find the main entrypoint and explain it.”")
        st.write("• “Suggest a small improvement to the API routes.”")

    if st.button("Clear results", use_container_width=True):
        st.session_state.last_answer = None
        st.session_state.last_status = "idle"
        st.rerun()

if submitted:
    question = question.strip()
    if not question:
        st.session_state.last_status = "idle"
        st.warning("Please enter a question first.")
    else:
        payload = {
            "question": question,
            "repo_name": repo_url.rstrip("/").split("/")[-1] if repo_url else "demo-repo",
            "files": [{"path": "context.txt", "text": files_text.strip() or "No file context provided."}],
        }
        st.session_state.last_status = "loading"

        with st.spinner("Asking the agent..."):
            try:
                health = requests.get(f"{API_ROOT}/health", timeout=10)
                health.raise_for_status()
                response = requests.post(f"{API_BASE}/agent", json=payload, timeout=60)
                response.raise_for_status()
                result = response.json()
                st.session_state.last_answer = result.get("answer", "No answer returned.")
                st.session_state.last_status = "ready"
            except Exception as exc:
                st.session_state.last_answer = f"The backend is not responding right now: {exc}"
                st.session_state.last_status = "error"

st.markdown("---")

if st.session_state.last_status == "ready" and st.session_state.last_answer:
    st.success("Response ready")
    st.markdown(
        f"""
        <div class="response-card">
            <h3 style="margin-top:0;">Answer</h3>
            <p style="margin-bottom:0; white-space:pre-wrap;">{st.session_state.last_answer}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
elif st.session_state.last_status == "error":
    st.error(st.session_state.last_answer or "The request failed.")
else:
    st.info("Enter a repository URL and question, then run the agent to see a live response.")
    st.markdown("### Suggested workflow")
    st.write("1. Paste a GitHub repository URL.")
    st.write("2. Ask a question about the repo or the code.")
    st.write("3. Optionally add file snippets to guide the response.")
