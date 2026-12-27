
import streamlit as st
from html import escape
from research_agent import (
    search_web,
    generate_research_report,
    understand_report
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Curio — Research Studio",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "selected_topic": "",
    "research_data": None,
    "discover_results": [],
    "understand_answer": "",
    "discover_query": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- TOPIC CATALOG ----------------

topic_categories = {
    "Artificial Intelligence": [
        "Machine Learning", "Deep Learning", "Generative AI",
        "Natural Language Processing", "Computer Vision",
        "AI in Healthcare", "AI in Education", "AI Ethics",
        "Robotics", "Neural Networks"
    ],
    "Cybersecurity": [
        "Ethical Hacking", "Network Security", "Cloud Security",
        "Digital Forensics", "Cryptography", "Malware Analysis",
        "Phishing Attacks", "Zero Trust Security",
        "Cyber Threat Intelligence", "Internet Privacy"
    ],
    "Technology": [
        "Quantum Computing", "Blockchain", "Internet of Things",
        "Augmented Reality", "Virtual Reality", "5G Technology",
        "Cloud Computing", "Edge Computing",
        "Software Engineering", "Human Computer Interaction"
    ],
    "Science": [
        "Genetics", "Space Exploration", "Astrophysics",
        "Climate Science", "Nanotechnology", "Biotechnology",
        "Renewable Energy", "Neuroscience",
        "Marine Biology", "Particle Physics"
    ],
    "Business": [
        "Digital Marketing", "Entrepreneurship", "E-commerce",
        "Financial Technology", "Business Analytics",
        "Supply Chain Management", "Project Management",
        "Consumer Behaviour", "Leadership", "Innovation"
    ],
    "Education": [
        "Online Learning", "Educational Psychology",
        "Personalized Learning", "STEM Education",
        "Digital Classrooms", "Learning Management Systems",
        "Critical Thinking", "Academic Research",
        "Gamification in Education", "Future of Universities"
    ],
    "Health": [
        "Public Health", "Mental Wellbeing",
        "Medical Technology", "Telemedicine",
        "Nutrition Science", "Human Anatomy",
        "Medical Imaging", "Genomics",
        "Preventive Healthcare", "Healthcare Innovation"
    ],
    "Environment": [
        "Climate Change", "Water Conservation",
        "Air Pollution", "Sustainable Cities",
        "Biodiversity", "Deforestation",
        "Solar Energy", "Wind Energy",
        "Waste Management", "Environmental Policy"
    ],
    "Psychology": [
        "Human Memory", "Cognitive Psychology",
        "Social Psychology", "Decision Making",
        "Emotional Intelligence", "Behavioural Science",
        "Motivation", "Personality Psychology",
        "Learning Behaviour", "Psychology of Technology"
    ],
    "Society": [
        "Digital Society", "Social Media",
        "Media Literacy", "Globalization",
        "Cultural Diversity", "Urban Development",
        "Digital Inclusion", "Youth Innovation",
        "Future of Work", "Technology and Society"
    ]
}

research_angles = [
    "Introduction and fundamentals",
    "History and evolution",
    "Real-world applications",
    "Latest developments",
    "Benefits and opportunities",
    "Challenges and limitations",
    "Ethical considerations",
    "Future trends",
    "Case studies and examples",
    "Comparison of approaches"
]

topic_catalog = [
    {
        "category": category,
        "topic": f"{topic}: {angle}"
    }
    for category, topics in topic_categories.items()
    for topic in topics
    for angle in research_angles
]

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --lavender: #DCCBFA;
    --purple: #8962C9;
    --deep: #30263D;
    --muted: #51495D;
    --background: #F8F5FD;
    --border: #E7DDF3;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--deep) !important;
}

.stApp {
    background: var(--background);
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1150px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

/* BRAND */

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: var(--deep) !important;
}

.brand span {
    color: var(--purple) !important;
}

/* HERO */

.hero {
    padding: 45px 10px 35px;
    text-align: center;
}

.hero-label {
    color: #7653B5 !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--deep) !important;
    font-size: clamp(38px, 6vw, 62px);
    font-weight: 800;
    letter-spacing: -3px;
    line-height: 1.12;
    margin: 16px 0;
}

.hero h1 span {
    color: var(--purple) !important;
}

.hero p {
    color: var(--muted) !important;
    font-size: 15px;
    line-height: 1.8;
}

/* HEADINGS AND TEXT */

.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp p, .stApp li {
    color: var(--deep);
}

.section-heading {
    font-family: 'Manrope', sans-serif;
    font-weight: 800;
    font-size: 24px;
    color: var(--deep) !important;
    margin-bottom: 5px;
}

.section-description {
    color: var(--muted) !important;
    font-size: 13px;
    margin-bottom: 20px;
}

/* CARDS */

.info-card {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 22px;
    min-height: 155px;
    margin-bottom: 12px;
    transition: 0.2s ease;
}

.info-card:hover {
    border-color: #C7B0ED;
    transform: translateY(-2px);
}

.info-card h3 {
    font-size: 17px;
    color: var(--deep) !important;
}

.info-card p {
    font-size: 13px;
    line-height: 1.7;
    color: var(--muted) !important;
}

/* ALL FORM LABELS */

.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stWidgetLabel"] label {
    color: #30263D !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
.stApp input,
.stApp textarea {
    background: #FFFFFF !important;
    color: #30263D !important;
    border-radius: 13px;
    border-color: #DCCFEB !important;
    -webkit-text-fill-color: #30263D !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #777080 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #777080 !important;
}

.stApp input:focus,
.stApp textarea:focus {
    border-color: #9670D9 !important;
    box-shadow: 0 0 0 2px #E9DDFB !important;
}

/* DROPDOWNS */

.stApp [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-color: #DCCFEB !important;
}

.stApp [data-baseweb="select"] *,
.stApp [data-baseweb="popover"] * {
    color: #30263D !important;
}

/* BUTTONS */

.stButton > button {
    background: #CDB6F2 !important;
    color: #30243F !important;
    border: 1px solid #BDA2EA !important;
    border-radius: 14px;
    min-height: 43px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #B99AE9 !important;
    color: #241B30 !important;
    border-color: #A989E1 !important;
    transform: translateY(-1px);
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid var(--border);
}

.stTabs [data-baseweb="tab"] {
    color: #41364F !important;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    color: #7653B5 !important;
}

/* RESULTS */

.result-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 19px;
    margin: 12px 0;
}

.result-card h4 {
    color: var(--deep) !important;
    margin: 0 0 8px;
}

.result-card p {
    color: var(--muted) !important;
    font-size: 13px;
    line-height: 1.7;
}

.result-card a {
    color: #704CB0 !important;
    font-weight: 700;
    text-decoration: none;
}

/* CAPTIONS AND METRICS */

.stApp [data-testid="stCaptionContainer"] {
    color: #51495D !important;
}

.stApp [data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border: 1px solid var(--border);
    border-radius: 16px;
}

.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"] {
    color: #30263D !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #51495D !important;
    font-size: 12px;
    padding-top: 45px;
}

hr {
    border-color: #E7DDF3;
}

</style>
""", unsafe_allow_html=True)

# ---------------- BRAND AND HERO ----------------

st.markdown("""
<div class="brand">✳ Curio<span>.</span></div>

<div class="hero">
    <div class="hero-label">YOUR PERSONAL RESEARCH SPACE</div>
    <h1>Curiosity starts<br>with <span>one question.</span></h1>
    <p>
        Explore ideas, discover knowledge, and understand the world
        with your AI-powered research companion.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------

explore_tab, discover_tab, research_tab, understand_tab = st.tabs([
    "✳ Explore",
    "⌕ Discover",
    "↗ Research Studio",
    "✧ Understand"
])

# ---------------- EXPLORE ----------------

with explore_tab:
    st.markdown(
        '<div class="section-heading">Explore something new.</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Find your next research obsession.</div>',
        unsafe_allow_html=True
    )

    st.metric("Research topic ideas", f"{len(topic_catalog):,}")

    search_topic = st.text_input(
        "Search topics",
        placeholder="Try artificial intelligence, robotics, cybersecurity..."
    )

    selected_category = st.selectbox(
        "Choose a category",
        ["All categories"] + list(topic_categories.keys())
    )

    filtered_topics = topic_catalog

    if selected_category != "All categories":
        filtered_topics = [
            item for item in filtered_topics
            if item["category"] == selected_category
        ]

    if search_topic:
        filtered_topics = [
            item for item in filtered_topics
            if search_topic.lower() in item["topic"].lower()
            or search_topic.lower() in item["category"].lower()
        ]

    st.caption(f"{len(filtered_topics):,} matching topic ideas")

    if filtered_topics:
        for index in range(0, min(len(filtered_topics), 20), 2):
            columns = st.columns(2)

            for column, item in zip(
                columns,
                filtered_topics[index:index + 2]
            ):
                with column:
                    st.markdown(
                        f"""
                        <div class="info-card">
                            <h3>{escape(item['topic'])}</h3>
                            <p>{escape(item['category'])}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    if st.button(
                        "Research this topic ↗",
                        key=f"topic_{index}_{item['topic']}"
                    ):
                        st.session_state.selected_topic = item["topic"]
                        st.success("Topic selected! Open Research Studio.")

    else:
        st.info("No matching topics. Try another search.")

    custom_topic = st.text_input(
        "Have your own idea?",
        placeholder="Enter any topic you want to research..."
    )

    if st.button("Use my own topic"):
        if custom_topic.strip():
            st.session_state.selected_topic = custom_topic.strip()
            st.success("Your topic is ready in Research Studio.")
        else:
            st.warning("Please enter a topic first.")

# ---------------- DISCOVER ----------------

with discover_tab:
    st.markdown(
        '<div class="section-heading">Discover knowledge.</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Find real online resources related to your interests.</div>',
        unsafe_allow_html=True
    )

    discover_query = st.text_input(
        "What do you want to discover?",
        value=st.session_state.discover_query,
        placeholder="Search for research papers, technologies, ideas..."
    )

    if st.button("Search the web ↗", key="discover_button"):
        if discover_query.strip():
            try:
                with st.spinner("Searching the web..."):
                    st.session_state.discover_results = search_web(
                        discover_query.strip(),
                        max_results=10
                    )
                    st.session_state.discover_query = discover_query.strip()

            except Exception as error:
                st.error(f"Search failed: {error}")

        else:
            st.warning("Please enter something to search.")

    if st.session_state.discover_results:
        st.markdown("### Search results")

        for result in st.session_state.discover_results:
            title = escape(str(result.get("title", "Untitled")))
            url = str(result.get("url", ""))
            description = escape(
                str(result.get("information", ""))
            )

            st.markdown(
                f"""
                <div class="result-card">
                    <h4>{title}</h4>
                    <p>{description}</p>
                    <a href="{escape(url, quote=True)}"
                       target="_blank"
                       rel="noopener noreferrer">
                       Open source ↗
                    </a>
                </div>
                """,
                unsafe_allow_html=True
            )

# ---------------- RESEARCH STUDIO ----------------

with research_tab:
    st.markdown(
        '<div class="section-heading">Your research studio.</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Turn a question into a structured research report.</div>',
        unsafe_allow_html=True
    )

    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:
        st.warning(
            "Gemini API key not found. Add GEMINI_API_KEY to "
            "your Streamlit Community Cloud Secrets."
        )

    topic = st.text_input(
        "Research topic",
        value=st.session_state.selected_topic,
        placeholder="Example: How artificial intelligence is changing cybersecurity"
    )

    research_depth = st.selectbox(
        "Research focus",
        [
            "General overview",
            "Academic and detailed",
            "Beginner-friendly explanation",
            "Technology and real-world applications"
        ]
    )

    if st.button("Generate my research report ✨", key="generate_report"):
        if not topic.strip():
            st.warning("Please enter a research topic.")

        elif not api_key:
            st.error("Please configure your Gemini API key in Streamlit Secrets.")

        else:
            try:
                with st.spinner("Curio is researching your topic..."):
                    research_prompt = (
                        f"{topic.strip()}. Research focus: {research_depth}."
                    )

                    st.session_state.research_data = generate_research_report(
                        research_prompt,
                        api_key
                    )
                    st.session_state.understand_answer = ""

            except Exception as error:
                st.error(f"Research could not be completed: {error}")

    if st.session_state.research_data:
        data = st.session_state.research_data

        st.markdown("---")
        st.markdown("### Your research report")
        st.markdown(f"**Topic:** {data['topic']}")
        st.markdown(data["report"])

        st.markdown("---")
        st.markdown("### Sources")

        for source in data.get("sources", []):
            title = escape(str(source.get("title", "Source")))
            url = escape(str(source.get("url", "")), quote=True)

            st.markdown(f"- [{title}]({url})")

# ---------------- UNDERSTAND ----------------

with understand_tab:
    st.markdown(
        '<div class="section-heading">Make knowledge click.</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Understand difficult ideas without the complicated language.</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.research_data:
        st.info(
            "Generate a research report first in Research Studio. "
            "It will appear here."
        )

    else:
        st.markdown(
            f"**Current topic:** "
            f"{escape(st.session_state.research_data['topic'])}"
        )

        question = st.text_area(
            "What would you like Curio to explain?",
            placeholder=(
                "Explain this report in simple words, summarize the key "
                "findings, or give me examples..."
            ),
            height=120
        )

        if st.button("Help me understand ✨", key="understand_button"):
            if not question.strip():
                st.warning("Please enter a question or request.")

            else:
                api_key = st.secrets.get("GEMINI_API_KEY", "")

                if not api_key:
                    st.error("Gemini API key is missing from Streamlit Secrets.")

                else:
                    try:
                        with st.spinner("Curio is preparing your explanation..."):
                            st.session_state.understand_answer = understand_report(
                                st.session_state.research_data["report"],
                                question,
                                api_key
                            )

                    except Exception as error:
                        st.error(f"Could not generate an explanation: {error}")

        if st.session_state.understand_answer:
            st.markdown("---")
            st.markdown("### Your explanation")
            st.markdown(st.session_state.understand_answer)

# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    ✳ Curio — Stay curious. Keep discovering.
</div>
""", unsafe_allow_html=True)


