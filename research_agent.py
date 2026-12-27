
from crewai import Agent, Task, Crew, LLM
from ddgs import DDGS


def search_web(topic):
    results = []

    with DDGS() as ddgs:
        search_results = list(ddgs.text(topic, max_results=5))

        for result in search_results:
            results.append({
                "title": result.get("title", "Untitled source"),
                "url": result.get("href", ""),
                "information": result.get("body", "")
            })

    return results


def generate_research_report(topic, api_key):
    if not api_key:
        raise ValueError("Gemini API key is not configured.")

    sources = search_web(topic)

    if not sources:
        raise ValueError("No web search results were found.")

    source_text = "\n\n".join(
        f"Title: {source['title']}\n"
        f"URL: {source['url']}\n"
        f"Information: {source['information']}"
        for source in sources
    )

    llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key
    )

    agent = Agent(
        role="AI Research Analyst",
        goal="Create accurate and structured research reports.",
        backstory=(
            "You are a careful research analyst who evaluates "
            "online information and explains complex topics clearly."
        ),
        llm=llm,
        verbose=True
    )

    task = Task(
        description=f"""
        Research this topic: {topic}

        Use these web search results:

        {source_text}

        Create a report with:
        1. Introduction
        2. Key findings
        3. Detailed analysis
        4. Conclusion
        5. Sources

        Use only the supplied search results as evidence.
        Do not invent facts or references.
        """,
        expected_output=(
            "A structured research report with introduction, "
            "findings, analysis, conclusion and source references."
        ),
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )

    report = crew.kickoff()

    return {
        "report": str(report),
        "sources": sources
    }

