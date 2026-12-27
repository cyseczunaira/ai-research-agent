
import streamlit as st
from html import escape
from research_agent import (
    search_web,
    generate_research_report,
    understand_report
)

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Curio — Your Research Space",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "page": "Home",
    "selected_topic": "",
    "research_data": None,
    "pending_topic": "",
    "research_error": "",
    "discover_results": [],
    "discover_query": "",
    "understand_answer": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def navigate(page):
    st.session_state.page = page
    st.rerun()


# =====================================================
# TOPIC CATALOG
# =====================================================

categories = {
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
        "Public Health", "Medical Technology",
        "Telemedicine", "Nutrition Science", "Human Anatomy",
        "Medical Imaging", "Genomics", "Preventive Healthcare",
        "Healthcare Innovation", "Health Informatics"
    ],
    "Environment": [
        "Climate Change", "Water Conservation",
        "Air Pollution", "Sustainable Cities",
        "Biodiversity", "Deforestation", "Solar Energy",
        "Wind Energy", "Waste Management", "Environmental Policy"
    ],
    "Psychology": [
        "Human Memory", "Cognitive Psychology",
        "Social Psychology", "Decision Making",
        "Emotional Intelligence", "Behavioural Science",
        "Motivation", "Personality Psychology",
        "Learning Behaviour", "Psychology of Technology"
    ],
    "Society": [
        "Digital Society", "Social Media", "Media Literacy",
        "Globalization", "Cultural Diversity", "Urban Development",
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
    for category, topics in categories.items()
    for topic in topics
    for angle in research_angles
]

# =====================================================
# DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #F8F5FD;
    --lavender: #E9DDFC;
    --purple: #9670D9;
    --dark: #30263D;
    --muted: #51495D;
    --border: #E8DFF3;
    --white: #FFFFFF;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--dark) !important;
}

.stApp {
    background: var(--bg);
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1180px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--dark) !important;
}

p, li, label {
    color: var(--dark);
}

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: var(--dark);
}

.brand span {
    color: var(--purple);
}

.nav-caption {
    color: #7653B5;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 22px 0 8px;
}

.hero {
    text-align: center;
    padding: 55px 10px 38px;
}

.hero-label {
    color: #7653B5;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--dark);
    font-size: clamp(38px, 6vw, 66px);
    font-weight: 800;
    letter-spacing: -3px;
    line-height: 1.12;
    margin: 17px 0;
}

.hero h1 span {
    color: var(--purple);
}

.hero p {
    color: var(--muted);
    font-size: 15px;
    line-height: 1.8;
}

.section-title {
    font-family: 'Manrope', sans-serif;
    font-size: 26px;
    font-weight: 800;
    color: var(--dark);
    letter-spacing: -1px;
}

.subtext {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.7;
}

.info-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 21px;
    padding: 23px;
    margin-bottom: 13px;
    min-height: 145px;
    transition: 0.2s ease;
}

.info-card:hover {
    border-color: #C6ADEB;
    transform: translateY(-2px);
}

.info-card h3 {
    font-size: 17px;
    color: var(--dark);
}

.info-card p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.7;
}

.report-cover {
    background: linear-gradient(135deg, #EEE5FC, #F8F3FF);
    border: 1px solid #DFD0F4;
    border-radius: 25px;
    padding: 32px;
    margin: 18px 0 25px;
}

.report-label {
    color: #7653B5;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.report-cover h1 {
    font-size: clamp(27px, 4vw, 42px);
    line-height: 1.2;
    letter-spacing: -1.5px;
    margin: 14px 0;
}

.report-cover p {
    color: var(--muted);
    font-size: 13px;
}

.report-section {
    background: white;
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 24px;
    margin: 15px 0;
}

.report-section h3 {
    font-size: 19px;
}

.source-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 17px;
    margin: 10px 0;
}

.source-card a {
    color: #7653B5 !important;
    font-weight: 700;
    text-decoration: none;
}

.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #30263D !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

.stApp input, .stApp textarea {
    background: white !important;
    color: #30263D !important;
    border-color: #DCCFEB !important;
    border-radius: 14px !important;
    -webkit-text-fill-color: #30263D !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #777080 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #777080 !important;
}

.stApp [data-baseweb="select"] > div {
    background: white !important;
    border-color: #DCCFEB !important;
}

.stApp [data-baseweb="select"] * {
    color: #30263D !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #CDB6F2 !important;
    color: #30243F !important;
    border: 1px solid #BDA2EA !important;
    border-radius: 15px !important;
    min-height: 45px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #B99AE9 !important;
    color: #241B30 !important;
    border-color: #A989E1 !important;
}

.stApp [data-testid="stCaptionContainer"] {
    color: #51495D !important;
}

.stApp [data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 17px;
}

.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"] {
    color: #30263D !important;
}

hr {
    border-color: var(--border);
}

.footer {
    color: var(--muted);
    text-align: center;
    font-size: 12px;
    padding-top: 45px;
}

@media(max-width: 650px) {
    .hero { padding: 35px 5px; }
    .hero h1 { letter-spacing: -2px; }
    .report-cover { padding: 22px; }
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# HEADER AND NAVIGATION
# =====================================================

top_left, top_right = st.columns([3, 2])

with top_left:
    st.markdown(
        '<div class="brand">✳ Curio<span>.</span></div>',
        unsafe_allow_html=True
    )

with top_right:
    nav1, nav2, nav3 = st.columns(3)

    with nav1:
        if st.button("Home", use_container_width=True):
            navigate("Home")

    with nav2:
        if st.button("Explore", use_container_width=True):
            navigate("Explore")

    with nav3:
        if st.button("Discover", use_container_width=True):
            navigate("Discover")

if st.session_state.page in ["Research Studio", "Understand"]:
    st.markdown('<div class="nav-caption">YOUR WORKSPACE</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        if st.button("↗ Research Studio", use_container_width=True):
            navigate("Research Studio")

    with c2:
        if st.button("✧ Understand", use_container_width=True):
            navigate("Understand")

st.divider()

# =====================================================
# HOME PAGE
# =====================================================

if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">YOUR PERSONAL RESEARCH SPACE</div>
        <h1>Curiosity starts<br>with <span>one question.</span></h1>
        <p>
            Explore ideas, discover knowledge, and understand the world
            with your AI-powered research companion.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">What are you curious about?</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p class="subtext">Ask anything. Curio will help turn your question into research.</p>',
        unsafe_allow_html=True
    )

    with st.form("main_research_form"):
        question = st.text_area(
            "Your research question",
            placeholder="Example: How is artificial intelligence transforming cybersecurity?",
            height=105,
            label_visibility="visible"
        )

        submit = st.form_submit_button(
            "Generate my research report ✨",
            use_container_width=True
        )

    if submit:
        if not question.strip():
            st.warning("Please enter a research question.")
        else:
            st.session_state.pending_topic = question.strip()
            st.session_state.selected_topic = question.strip()
            st.session_state.research_error = ""
            st.session_state.research_data = None
            st.session_state.understand_answer = ""
            navigate("Research Studio")

    st.markdown("---")

    st.markdown(
        '<div class="section-title">Explore Curio</div>',
        unsafe_allow_html=True
    )

    cards = [
        ("✳ Explore", "Browse over 1,000 research topic ideas."),
        ("⌕ Discover", "Find online resources and useful sources."),
        ("↗ Research Studio", "Generate detailed research reports."),
        ("✧ Understand", "Learn difficult concepts in simple words.")
    ]

    columns = st.columns(2)

    destinations = ["Explore", "Discover", "Research Studio", "Understand"]

    for i, (icon, description) in enumerate(cards):
        with columns[i % 2]:
            st.markdown(
                f"""
                <div class="info-card">
                    <h3>{escape(icon)}</h3>
                    <p>{escape(description)}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                f"Open {destinations[i]} ↗",
                key=f"home_{i}",
                use_container_width=True
            ):
                navigate(destinations[i])

# =====================================================
# EXPLORE PAGE
# =====================================================

elif st.session_state.page == "Explore":

    st.markdown('<div class="section-title">Explore something new.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtext">Find your next research obsession.</p>',
        unsafe_allow_html=True
    )

    st.metric("Research topic ideas", f"{len(topic_catalog):,}")

    search = st.text_input(
        "Search topics",
        placeholder="Try AI, cybersecurity, science..."
    )

    category = st.selectbox(
        "Choose a category",
        ["All categories"] + list(categories.keys())
    )

    filtered = topic_catalog

    if category != "All categories":
        filtered = [x for x in filtered if x["category"] == category]

    if search:
        filtered = [
            x for x in filtered
            if search.lower() in x["topic"].lower()
            or search.lower() in x["category"].lower()
        ]

    st.caption(f"{len(filtered):,} matching topic ideas")

    if filtered:
        for i in range(0, min(len(filtered), 30), 2):
            columns = st.columns(2)

            for column, item in zip(columns, filtered[i:i+2]):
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
                        key=f"explore_{i}_{escape(item['topic'])}",
                        use_container_width=True
                    ):
                        st.session_state.pending_topic = item["topic"]
                        st.session_state.selected_topic = item["topic"]
                        st.session_state.research_data = None
                        navigate("Research Studio")
    else:
        st.info("No matching topics found.")

    custom = st.text_input(
        "Your own research idea",
        placeholder="Enter any topic..."
    )

    if st.button("Research my idea"):
        if custom.strip():
            st.session_state.pending_topic = custom.strip()
            st.session_state.selected_topic = custom.strip()
            st.session_state.research_data = None
            navigate("Research Studio")
        else:
            st.warning("Enter a topic first.")

# =====================================================
# DISCOVER PAGE
# =====================================================

elif st.session_state.page == "Discover":

    st.markdown('<div class="section-title">Discover knowledge.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtext">Search the web for useful information and resources.</p>',
        unsafe_allow_html=True
    )

    with st.form("discover_form"):
        query = st.text_input(
            "What do you want to discover?",
            value=st.session_state.discover_query,
            placeholder="Search research papers, technologies, ideas..."
        )

        search_button = st.form_submit_button(
            "Search the web ↗",
            use_container_width=True
        )

    if search_button:
        if query.strip():
            try:
                with st.spinner("Finding useful resources..."):
                    st.session_state.discover_results = search_web(
                        query.strip(),
                        max_results=10
                    )
                    st.session_state.discover_query = query.strip()
            except Exception as error:
                st.error(f"Search failed: {error}")
        else:
            st.warning("Enter a search query.")

    for source in st.session_state.discover_results:
        title = escape(str(source.get("title", "Untitled")))
        description = escape(str(source.get("information", "")))
        url = str(source.get("url", ""))

        st.markdown(
            f"""
            <div class="source-card">
                <h4>{title}</h4>
                <p>{description}</p>
                <a href="{escape(url, quote=True)}" target="_blank"
                   rel="noopener noreferrer">Open source ↗</a>
            </div>
            """,
            unsafe_allow_html=True
        )

# =====================================================
# RESEARCH STUDIO
# =====================================================

elif st.session_state.page == "Research Studio":

    st.markdown('<div class="section-title">Your research studio.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtext">A dedicated space for your research and findings.</p>',
        unsafe_allow_html=True
    )

    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:
        st.error("GEMINI_API_KEY is missing from Streamlit Cloud Secrets.")

    if st.session_state.pending_topic and not st.session_state.research_data:

        topic_to_research = st.session_state.pending_topic

        if api_key:
            try:
                with st.spinner("✳ Curio is researching your question. This may take a little while..."):
                    st.session_state.research_data = generate_research_report(
                        topic_to_research,
                        api_key
                    )
                    st.session_state.pending_topic = ""
                    st.session_state.research_error = ""
            except Exception as error:
                st.session_state.research_error = str(error)
                st.session_state.pending_topic = ""

    if st.session_state.research_error:
        st.error(
            "Curio couldn't complete this research request: "
            + st.session_state.research_error
        )

        if st.button("Try another research question"):
            st.session_state.research_error = ""
            navigate("Home")

    if st.session_state.research_data:

        data = st.session_state.research_data

        st.markdown(
            f"""
            <div class="report-cover">
                <div class="report-label">CURIO RESEARCH REPORT</div>
                <h1>{escape(str(data['topic']))}</h1>
                <p>Prepared by Curio · AI-powered research and analysis</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### Contents")

        contents = [
            "Introduction",
            "Background",
            "Key findings",
            "Detailed analysis",
            "Real-world applications",
            "Challenges and limitations",
            "Conclusion"
        ]

        for item in contents:
            st.markdown(f"- {item}")

        st.markdown("---")

        st.markdown("### Your research")

        st.markdown(data["report"])

        st.markdown("---")

        st.markdown("### References and sources")

        sources = data.get("sources", [])

        if sources:
            for i, source in enumerate(sources, 1):
                title = escape(str(source.get("title", "Source")))
                url = str(source.get("url", ""))
                description = escape(
                    str(source.get("information", ""))
                )

                st.markdown(
                    f"""
                    <div class="source-card">
                        <h4>Source {i}: {title}</h4>
                        <p>{description}</p>
                        <a href="{escape(url, quote=True)}"
                           target="_blank"
                           rel="noopener noreferrer">
                           Visit original source ↗
                        </a>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.info("No web sources were returned for this report.")

        st.markdown("---")

        if st.button("Understand this report ✧", use_container_width=True):
            navigate("Understand")

        if st.button("Start new research", use_container_width=True):
            st.session_state.research_data = None
            st.session_state.pending_topic = ""
            st.session_state.understand_answer = ""
            navigate("Home")

    elif not st.session_state.pending_topic and not st.session_state.research_error:
        st.info("No research report yet. Start with a question on the Home page.")

# =====================================================
# UNDERSTAND PAGE
# =====================================================

elif st.session_state.page == "Understand":

    st.markdown('<div class="section-title">Make knowledge click.</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtext">Ask Curio to simplify, explain, and teach you.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.research_data:
        st.info("Generate a research report first.")
    else:
        data = st.session_state.research_data

        st.markdown(
            f"**Your topic:** {escape(str(data['topic']))}"
        )

        with st.form("understand_form"):
            question = st.text_area(
                "What would you like to understand?",
                placeholder=(
                    "Explain this report in simple language, "
                    "summarize it, or give me examples..."
                ),
                height=120
            )

            ask = st.form_submit_button(
                "Explain it to me ✨",
                use_container_width=True
            )

        if ask:
            if not question.strip():
                st.warning("Please enter a question.")
            else:
                api_key = st.secrets.get("GEMINI_API_KEY", "")

                try:
                    with st.spinner("Curio is preparing your explanation..."):
                        st.session_state.understand_answer = understand_report(
                            data["report"],
                            question,
                            api_key
                        )
                except Exception as error:
                    st.error(f"Explanation failed: {error}")

        if st.session_state.understand_answer:
            st.markdown("---")
            st.markdown("### Your explanation")
            st.markdown(st.session_state.understand_answer)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        ✳ Curio — Stay curious. Keep discovering.
    </div>
    """,
    unsafe_allow_html=True
)




