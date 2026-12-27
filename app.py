
import streamlit as st
from research_agent import generate_research_report

st.set_page_config(
    page_title="Curio — Research Studio",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --lavender: #DCCBFA;
    --purple: #9470D9;
    --dark: #342B43;
    --muted: #8C8498;
    --surface: #FFFFFF;
    --background: #F8F5FC;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--background);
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
    letter-spacing: -1.5px;
}

.brand span {
    color: var(--purple);
}

.top-label {
    color: var(--purple);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero {
    padding: 65px 20px 35px 20px;
    text-align: center;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--dark);
    font-size: clamp(38px, 6vw, 65px);
    line-height: 1.12;
    letter-spacing: -3px;
    font-weight: 800;
    margin: 15px 0;
}

.hero h1 span {
    color: var(--purple);
}

.hero p {
    color: var(--muted);
    font-size: 16px;
    line-height: 1.8;
}

.stTextInput > div > div > input {
    background: white;
    border: 1px solid #E8DFF4;
    border-radius: 18px;
    padding: 18px;
    color: var(--dark);
    font-size: 15px;
}

.stTextInput > div > div > input:focus {
    border-color: var(--purple);
    box-shadow: 0 0 0 2px #E9DDFB;
}

.stButton > button {
    background: linear-gradient(135deg, #A98BE8, #8664D0);
    color: white;
    border: none;
    border-radius: 18px;
    min-height: 52px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 700;
    font-size: 15px;
    transition: all 0.2s ease;
    box-shadow: 0 8px 22px #B9A1E655;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 25px #B9A1E677;
    color: white;
    border: none;
}

.section-label {
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 800;
    color: var(--purple);
    text-transform: uppercase;
    margin-bottom: 10px;
}

.info-card {
    background: white;
    border: 1px solid #EEE7F6;
    border-radius: 22px;
    padding: 22px;
    height: 100%;
}

.info-card h3 {
    color: var(--dark);
    font-size: 17px;
    font-weight: 700;
}

.info-card p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.7;
}

.stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
    color: var(--dark);
    font-family: 'Manrope', sans-serif;
}

.stAlert {
    border-radius: 16px;
}

hr {
    border-color: #EAE2F2;
    margin: 35px 0;
}

.footer {
    text-align: center;
    color: #A69CAF;
    font-size: 12px;
    padding-top: 50px;
}

@media (max-width: 600px) {
    .hero {
        padding: 40px 5px 25px;
    }
    .hero h1 {
        letter-spacing: -2px;
    }
}
</style>
""", unsafe_allow_html=True)

# Navigation
st.markdown("""
<div class="brand">curio<span>✳</span></div>
""", unsafe_allow_html=True)

st.divider()

# Hero section
st.markdown("""
<div class="hero">
    <div class="top-label">YOUR PERSONAL RESEARCH STUDIO</div>
    <h1>Curiosity looks<br>good <span>on you.</span></h1>
    <p>Big questions deserve better answers.<br>
    Explore a topic and let the research begin.</p>
</div>
""", unsafe_allow_html=True)

# Research input
st.markdown('<div class="section-label">01 — YOUR NEXT DEEP DIVE</div>',
            unsafe_allow_html=True)

topic = st.text_input(
    "Research topic",
    placeholder="What have you been curious about lately?",
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

generate = st.button(
    "✳  Generate my research report",
    use_container_width=True
)

if generate:
    if not topic.strip():
        st.warning("Add a research topic first!")
    else:
        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            st.error("Gemini API key is not configured.")
        else:
            with st.spinner("Exploring sources and connecting the dots..."):
                try:
                    report = generate_research_report(topic, api_key)

                    st.success("Your research report is ready!")

                    st.divider()

                    st.markdown(
                        '<div class="section-label">02 — YOUR RESEARCH REPORT</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(report)

                    st.download_button(
                        label="↓ Download your report",
                        data=report,
                        file_name="curio_research_report.md",
                        mime="text/markdown",
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

# Feature cards
st.divider()

st.markdown(
    '<div class="section-label">MADE FOR THE CURIOUS</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>✳ Explore</h3>
        <p>Turn your random questions into meaningful research journeys.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>⌕ Discover</h3>
        <p>Gather useful information from online search results.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>↗ Understand</h3>
        <p>Get organized findings, analysis and references in one place.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    CURIO ✳ MADE FOR THE ENDLESSLY CURIOUS
</div>
""", unsafe_allow_html=True)


                   
