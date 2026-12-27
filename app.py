
import streamlit as st

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI Research Agent")
st.write("Your AI-powered research assistant.")

st.divider()

topic = st.text_input(
    "Enter your research topic",
    placeholder="e.g., Artificial Intelligence in Cybersecurity"
)

if st.button("Generate Research Report"):
    if topic.strip():
        st.info(f"Your research topic: {topic}")
    else:
        st.warning("Please enter a research topic first.")
