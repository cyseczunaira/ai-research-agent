
from crewai import Agent, Task, Crew, LLM
from ddgs import DDGS


def search_web(topic, max_results=10):
    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(
            topic,
            max_results=max_results
        )

        for result in search_results:
            results.append({
                "title": result.get("title", "Untitled"),
                "url": result.get("href", ""),
                "information": result.get("body", "")
            })

    return results


def create_agent(api_key):
    if not api_key:
        raise ValueError("Gemini API key is missing.")

    llm = LLM(
        model="gemini/gemini-3.5-flash-lite",
        api_key=api_key
    )

    return Agent(
        role="AI Research Analyst and Learning Assistant",
        goal="Research, analyze, and explain information accurately.",
        backstory=(
            "You are a careful research analyst and an excellent teacher. "
            "You explain complex subjects in accessible language and "
            "never invent sources."
        ),
        llm=llm,
        verbose=False
    )


def generate_research_report(topic, api_key):
    sources = search_web(topic, max_results=10)

    if not sources:
        raise ValueError("No search results were found.")

    source_text = "\n\n".join(
        f"Title: {source['title']}\n"
        f"URL: {source['url']}\n"
        f"Information: {source['information']}"
        for source in sources
    )

    agent = create_agent(api_key)

    task = Task(
        description=f"""
        Research this topic: {topic}

        Use these web search results:
        {source_text}

        Create a structured research report containing:

        1. Introduction
        2. Background
        3. Key findings
        4. Detailed analysis
        5. Real-world applications
        6. Challenges and limitations
        7. Conclusion

        Cite relevant URLs from the supplied search results.
        Never invent statistics, quotations, or references.
        Mention uncertainty where evidence is insufficient.
        """,
        expected_output="A detailed, structured research report.",
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=False
    )

    report = crew.kickoff()

    return {
        "topic": topic,
        "report": str(report),
        "sources": sources
    }


def understand_report(report, question, api_key):
    agent = create_agent(api_key)

    task = Task(
        description=f"""
        You are Curio's learning assistant.

        Use this research report as your main source:

        {report}

        User request:
        {question}

        Explain concepts clearly and accurately.
        Use simple language where appropriate.
        Do not invent information.
        If the report does not contain enough information,
        clearly say so.
        """,
        expected_output="A clear, helpful educational response.",
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=False
    )

    return str(crew.kickoff())


