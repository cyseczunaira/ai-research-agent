
import streamlit as st
from research_agent import generate_research_report

st.set_page_config(
    page_title="Curio — Research Studio",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "research_data" not in st.session_state:
    st.session_state.research_data = None

if "active_feature" not in st.session_state:
    st.session_state.active_feature = None

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --purple: #9470D9;
    --dark: #342B43;
    --muted: #8C8498;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F8F5FC;
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 25px;
    font-weight: 800;
    color: var(--dark);
}

.brand span, .hero span {
    color: var(--purple);
}

.hero {
    padding: 55px 10px 35px;
    text-align: center;
}

.top-label, .section-label {
    color: var(--purple);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--dark);
    font-size: clamp(38px, 6vw, 65px);
    line-height: 1.12;
    letter-spacing: -3px;
    font-weight: 800;
}

.hero p {
    color: var(--muted);
    line-height: 1.8;
}

.stTextInput > div > div > input {
    background: white;
    border: 1px solid #E8DFF4;
    border-radius: 18px;
    padding: 18px;
}

.stButton > button {
    background: linear-gradient(135deg, #A98BE8, #8664D0);
    color: white;
    border: none;
    border-radius: 18px;
    min-height: 48px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    color: white;
    border: none;
}

.feature-card {
    background: white;
    border: 1px solid #EEE7F6;
    border-radius: 22px;
    padding: 20px;
    min-height: 125px;
}

.feature-card h3 {
    color: var(--dark);
    font-size: 17px;
}

.feature-card p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.6;
}

.panel {
    background: white;
    border: 1px solid #EEE7F6;
    border-radius: 20px;
    padding: 24px;
}

hr {
    border-color: #EAE2F2;
    margin: 30px 0;
}

.footer {
    text-align: center;
    color: #A69CAF;
    font-size: 12px;
    padding-top: 40px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="brand">curio<span>✳</span></div>',
            unsafe_allow_html=True)

st.divider()

st.markdown("""
<div class="hero">
    <div class="top-label">YOUR PERSONAL RESEARCH STUDIO</div>
    <h1>Curiosity looks<br>good <span>on you.</span></h1>
    <p>Big questions deserve better answers.<br>
    Explore a topic and let the research begin.</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="section-label">01 — YOUR NEXT DEEP DIVE</div>',
    unsafe_allow_html=True
)

topic = st.text_input(
    "Research topic",
    placeholder="What have you been curious about lately?",
    label_visibility="collapsed"
)

if st.button("✳ Generate my research report", use_container_width=True):
    if not topic.strip():
        st.warning("Add a research topic first!")
    else:
        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            st.error("Gemini API key is not configured.")
        else:
            with st.spinner("Exploring sources and connecting the dots..."):
                try:
                    data = generate_research_report(topic, api_key)
                    st.session_state.research_data = data
                    st.session_state.active_feature = "understand"
                    st.success("Your research report is ready!")
                except Exception as e:
                    st.error(f"Something went wrong: {e}")

st.divider()

st.markdown(
    '<div class="section-label">MADE FOR THE CURIOUS</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>✳ Explore</h3>
        <p>Find inspiration for your next research question.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Explore topics ↗", key="explore_btn",
                 use_container_width=True):
        st.session_state.active_feature = "explore"

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>⌕ Discover</h3>
        <p>Explore the actual web sources behind your research.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("View sources ↗", key="discover_btn",
                 use_container_width=True):
        st.session_state.active_feature = "discover"

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>↗ Understand</h3>
        <p>Read and download your organized research report.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Read report ↗", key="understand_btn",
                 use_container_width=True):
        st.session_state.active_feature = "understand"

# Interactive feature panels

feature = st.session_state.active_feature
data = st.session_state.research_data

if feature:
    st.divider()

    if feature == "explore":
        st.markdown("## ✳ Explore your curiosity")
        st.write("Need inspiration? Here are some research ideas.")

        suggestions = [
            "How artificial intelligence is changing cybersecurity",
            "The future of quantum computing",
            "AI in smart cities and traffic management",
            "How deepfakes affect digital trust",
            "The role of blockchain in digital identity",
            "How machine learning detects cyber threats"
        ]

        for suggestion in suggestions:
            if st.button(suggestion, key=f"topic_{suggestion}"):
                st.session_state.selected_topic = suggestion
                st.rerun()

        if st.session_state.get("selected_topic"):
            st.info(
                f"Your selected topic: "
                f"{st.session_state.selected_topic}"
            )
            st.write("Copy this topic into the research box above.")

    elif feature == "discover":
        st.markdown("## ⌕ Discover your sources")

        if data and data.get("sources"):
            for i, source in enumerate(data["sources"], 1):
                st.markdown(f"### {i}. {source['title']}")
                st.write(source["information"])

                if source["url"]:
                    st.markdown(f"[Read original source ↗]({source['url']})")

                st.divider()
        else:
            st.info(
                "No sources yet. Generate a research report first "
                "to explore its web sources."
            )

    elif feature == "understand":
        st.markdown("## ↗ Understand your research")

        if data and data.get("report"):
            st.markdown(data["report"])

            st.download_button(
                "↓ Download your research report",
                data=data["report"],
                file_name="curio_research_report.md",
                mime="text/markdown",
                use_container_width=True
            )
        else:
            st.info(
                "Your research report will appear here after "
                "you generate one."
            )

st.markdown("""
<div class="footer">
    CURIO ✳ MADE FOR THE ENDLESSLY CURIOUS
</div>
""", unsafe_allow_html=True)
