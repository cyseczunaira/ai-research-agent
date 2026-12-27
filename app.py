
import streamlit as st
from research_agent import generate_research_report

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
        with st.spinner("Researching your topic. Please wait..."):
            try:
              report = generate_research_report(topic, api_key)
                

if st.button("Generate Research Report"):
    if topic.strip():
        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            st.error("Gemini API key is not configured.")
        else:
            with st.spinner("Researching your topic. Please wait..."):
                try:
                    report = generate_research_report(topic, api_key)
                    st.success("Research report generated!")
                    st.markdown(report)

                except Exception as e:
                    st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please enter a research topic first.")
