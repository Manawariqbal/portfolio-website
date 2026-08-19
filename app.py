
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Md Manawar Iqbal | AI Engineer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.hero {
    padding: 2.8rem 2.5rem;
    border: 1px solid rgba(128,128,128,.22);
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(99,102,241,.12), rgba(14,165,233,.06));
    margin-bottom: 2rem;
}

.hero h1 {
    font-size: clamp(2.4rem, 6vw, 4.7rem);
    line-height: 1.0;
    margin-bottom: .7rem;
    font-weight: 800;
    letter-spacing: -0.05em;
}

.hero .role {
    font-size: 1.25rem;
    font-weight: 600;
    opacity: .85;
}

.hero .summary {
    font-size: 1.02rem;
    line-height: 1.75;
    max-width: 850px;
    opacity: .82;
}

.pill {
    display: inline-block;
    padding: .35rem .75rem;
    margin: .25rem .2rem .25rem 0;
    border-radius: 999px;
    border: 1px solid rgba(128,128,128,.25);
    font-size: .82rem;
}

.card {
    border: 1px solid rgba(128,128,128,.2);
    border-radius: 18px;
    padding: 1.25rem;
    height: 100%;
    background: rgba(128,128,128,.035);
}

.card h3 {
    margin-top: 0;
}

.metric {
    border: 1px solid rgba(128,128,128,.2);
    border-radius: 16px;
    padding: 1rem;
    text-align: center;
}

.metric .value {
    font-size: 1.55rem;
    font-weight: 800;
}

.metric .label {
    font-size: .78rem;
    opacity: .7;
}

.section-title {
    font-size: 1.8rem;
    font-weight: 800;
    margin-top: 2.8rem;
    margin-bottom: 1rem;
}

.timeline {
    border-left: 2px solid rgba(99,102,241,.5);
    padding-left: 1.2rem;
    margin-left: .4rem;
}

.timeline-item {
    margin-bottom: 1.5rem;
}

.timeline-item .date {
    font-size: .82rem;
    opacity: .65;
    font-weight: 600;
}

a {
    text-decoration: none !important;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------- Data ----------
GITHUB_URL = "https://github.com/Manawariqbal/"  # Replace with your GitHub profile URL
LINKEDIN_URL = "https://www.linkedin.com/in/md-manawar-iqbal/"  # Replace with your LinkedIn profile URL
EMAIL = "mmiqbalmanawar@gmail.com"  # Replace with your email

skills = {
    "AI / GenAI": ["LLMs", "RAG", "Agentic AI", "Prompt Engineering", "Tool Calling", "Function Calling", "Embeddings"],
    "Agent Frameworks": ["LangChain", "LangGraph", "LCEL", "Multi-Agent Workflows"],
    "Backend": ["Python", "FastAPI", "Django", "Node.js", "REST APIs", "Async Programming"],
    "Data / Search": ["PostgreSQL", "Redis", "ChromaDB", "FAISS", "Kafka", "Spark", "PySpark"],
    "Cloud / DevOps": ["Azure", "AWS", "Docker", "Kubernetes", "Terraform", "CI/CD"],
    "Frontend": ["React", "Next.js", "TypeScript", "JavaScript", "Tailwind CSS"],
}

projects = [
    {
        "title": "AI Incident Assignment System",
        "tag": "Agentic AI • RAG • Production Engineering",
        "description": "An AI-powered incident workflow that retrieves relevant historical context, reasons over incident information, and supports automatic incident assignment.",
        "stack": "Python · FastAPI · LangChain · LangGraph · OpenAI · ChromaDB/FAISS · PostgreSQL · Redis · Docker",
        "highlights": [
            "Document ingestion, chunking and embeddings",
            "Contextual retrieval over historical incidents",
            "Structured outputs using Pydantic",
            "Agentic workflow with tool/function calling",
        ],
    },
    {
        "title": "AI Incident Investigation / Knowledge Assistant",
        "tag": "RAG • Enterprise Search",
        "description": "A retrieval-based assistant designed to answer operational questions from previous incident records and surface similar historical events.",
        "stack": "Python · RAG · Vector Search · LLMs · FastAPI",
        "highlights": [
            "Semantic retrieval over incident knowledge",
            "Historical incident similarity search",
            "Designed for faster troubleshooting and knowledge reuse",
        ],
    },
    {
        "title": "LinkedIn Job Mailer",
        "tag": "GenAI • Automation",
        "description": "A FastAPI + Gradio application that extracts job requirements from pasted LinkedIn content and generates a personalized recruiter application email.",
        "stack": "Python · FastAPI · Gradio · Groq · Pydantic · SMTP",
        "highlights": [
            "AI-powered job detail extraction",
            "Structured Pydantic schemas",
            "Human-readable application email generation",
            "Resume attachment and email delivery workflow",
        ],
    },
    {
        "title": "Resume Analyzer",
        "tag": "GenAI • API Engineering",
        "description": "A lightweight FastAPI service for uploading resumes, extracting PDF text and preparing it for downstream AI analysis.",
        "stack": "Python · FastAPI · PDF Processing · REST API",
        "highlights": [
            "Multipart file upload endpoint",
            "PDF text extraction",
            "Designed as a reusable backend microservice",
        ],
    },
]

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## Md Manawar Iqbal")
    st.caption("AI / GenAI Engineer")
    st.divider()
    st.markdown("### Navigate")
    page = st.radio(
        "Go to",
        ["Home", "Projects", "Skills", "Experience", "About", "Contact"],
        label_visibility="collapsed",
    )
    st.divider()
    st.markdown("**Open to:**")
    st.caption("AI Engineer · GenAI Engineer · Agentic AI Engineer · Backend Engineer")
    st.markdown(f"[GitHub ↗]({GITHUB_URL})")
    st.markdown(f"[LinkedIn ↗]({LINKEDIN_URL})")

# ---------- Home ----------
if page == "Home":
    st.markdown("""
    <div class="hero">
        <div class="pill">Open to AI / GenAI opportunities</div>
        <h1>Md Manawar<br>Iqbal.</h1>
        <div class="role">AI Engineer · Generative AI · Agentic AI · Backend</div>
        <p class="summary">
            Software Engineer focused on building practical AI systems — from RAG pipelines
            and LLM applications to agentic workflows, backend APIs and production data
            infrastructure. I enjoy turning ambiguous problems into reliable, usable systems.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, value, label in [
        (c1, "4", "Years experience"),
        (c2, "AI + Backend", "Core focus"),
        (c3, "Python", "Primary language"),
        (c4, "Immediate", "Availability"),
    ]:
        with col:
            st.markdown(f'<div class="metric"><div class="value">{value}</div><div class="label">{label}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">What I build</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    cards = [
        ("🤖 Agentic AI", "Tool-using agents, LangGraph workflows, structured outputs, retries and human-in-the-loop patterns."),
        ("🔎 RAG Systems", "Ingestion, chunking, embeddings, vector search, metadata filtering, retrieval and grounded generation."),
        ("⚙️ AI Backends", "FastAPI services, async processing, databases, caching, Docker and cloud-ready deployments."),
    ]
    for col, (title, body) in zip(cols, cards):
        with col:
            st.markdown(f'<div class="card"><h3>{title}</h3><p>{body}</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Featured work</div>', unsafe_allow_html=True)
    for p in projects[:3]:
        with st.container(border=True):
            st.markdown(f"### {p['title']}")
            st.caption(p["tag"])
            st.write(p["description"])
            st.write("**Stack:** " + p["stack"])

# ---------- Projects ----------
elif page == "Projects":
    st.title("Projects")
    st.write("Selected projects demonstrating my work across GenAI, agentic systems, backend engineering and automation.")

    for p in projects:
        with st.container(border=True):
            st.markdown(f"## {p['title']}")
            st.caption(p["tag"])
            st.write(p["description"])
            st.markdown("**Technology:** " + p["stack"])
            for h in p["highlights"]:
                st.markdown(f"- {h}")
            st.write("")

# ---------- Skills ----------
elif page == "Skills":
    st.title("Technical Skills")
    st.write("A practical stack spanning AI engineering, backend systems, data platforms and DevOps.")

    for category, items in skills.items():
        st.markdown(f"### {category}")
        st.markdown(" ".join([f'<span class="pill">{x}</span>' for x in items]), unsafe_allow_html=True)

# ---------- Experience ----------
elif page == "Experience":
    st.title("Experience")
    st.write("My experience combines enterprise software engineering, data engineering and applied Generative AI.")

    st.markdown('<div class="timeline">', unsafe_allow_html=True)

    experiences = [
        ("Software / Data Engineering", "HCLTech", "Enterprise Engineering",
         "Worked on data and backend systems involving streaming pipelines, Kafka, Spark/PySpark, cloud technologies and production reliability."),
        ("Generative AI Engineering", "AI Projects", "Applied AI",
         "Built RAG and agentic AI solutions using LLMs, LangChain/LangGraph, FastAPI, vector databases, structured outputs and tool calling."),
        ("Full Stack Engineering", "Earlier Experience", "Web Engineering",
         "Built applications using React, Next.js, TypeScript, Node.js and backend APIs, with Docker, Kubernetes and CI/CD exposure."),
    ]

    for role, company, area, body in experiences:
        st.markdown(
            f'<div class="timeline-item"><div class="date">{area}</div><h3>{role} · {company}</h3><p>{body}</p></div>',
            unsafe_allow_html=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### Engineering strengths")
    strengths = [
        "Designing APIs and modular backend services",
        "Building retrieval and LLM application pipelines",
        "Working with asynchronous and distributed workloads",
        "Debugging production issues systematically",
        "Connecting AI workflows with real business systems",
    ]
    for s in strengths:
        st.markdown(f"- {s}")

# ---------- About ----------
elif page == "About":
    st.title("About Me")
    st.write(
        "I'm Md Manawar Iqbal, an engineer interested in the intersection of software engineering "
        "and Generative AI. My current focus is building AI systems that are useful beyond a demo: "
        "grounded retrieval, reliable agent workflows, clean APIs, observability and deployment."
    )

    st.markdown("### My approach")
    a, b = st.columns(2)
    with a:
        st.markdown("""
        <div class="card">
        <h3>Build practically</h3>
        <p>I prefer solving a real workflow end-to-end: understand the problem, design the data flow,
        build the API, connect the model, test failure cases and make the system deployable.</p>
        </div>
        """, unsafe_allow_html=True)
    with b:
        st.markdown("""
        <div class="card">
        <h3>Keep learning</h3>
        <p>I continuously revise core CS and software engineering fundamentals while going deeper into
        LLMs, RAG, agents, distributed systems and cloud engineering.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Currently exploring")
    st.markdown("""
    - Advanced agentic architectures
    - Production RAG evaluation and retrieval quality
    - AI observability and reliability
    - MCP and tool-enabled AI systems
    - Scalable asynchronous AI backends
    """)

# ---------- Contact ----------
elif page == "Contact":
    st.title("Let's build something useful.")
    st.write("I'm exploring opportunities in AI Engineering, Generative AI, Agentic AI and backend engineering.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"### 📧 Email\n{EMAIL}")
        st.markdown(f"### 💻 GitHub\n[View GitHub ↗]({GITHUB_URL})")
    with c2:
        st.markdown(f"### 🔗 LinkedIn\n[Connect on LinkedIn ↗]({LINKEDIN_URL})")
        st.markdown("### 📍 Location\nIndia")

    st.divider()
    st.markdown("### Recruiter / Hiring Manager")
    st.write(
        "If you're hiring for an AI Engineer, Generative AI Engineer, Agentic AI Engineer or "
        "backend-focused role, I'd be happy to discuss how I can contribute."
    )

st.divider()
st.caption("© 2026 Md Manawar Iqbal · Built with Streamlit")
