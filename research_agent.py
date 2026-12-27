
import os
from crewai import Agent, Task, Crew, LLM
from ddgs import DDGS


def search_web(topic):
    """Search the web for information about a research topic."""
    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(topic, max_results=5)

        for result in search_results:
            results.append(
                f"Title: {result['title']}\n"
                f"URL: {result['href']}\n"
                f"Information: {result['body']}"
            )

    return "\n\n".join(results)


def generate_research_report(topic):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is not configured.")

    llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key
    )

    agent = Agent(
        role="AI Research Analyst",
        goal="Create accurate, clear and well-structured research reports.",
        backstory=(
            "You are a research analyst who evaluates online information "
            "and produces organized reports with source references."
        ),
        llm=llm,
        verbose=True
    )

    task = Task(
        description=f"""
        Research the following topic: {topic}

        Use the following web search results as your research material:

        {search_web(topic)}

        Write a structured report containing:
        1. Introduction
        2. Key findings
        3. Detailed analysis
        4. Conclusion
        5. Sources with their URLs

        Do not invent facts or sources. Clearly identify information
        that cannot be verified from the supplied results.
        """,
        expected_output=(
            "A detailed research report with headings, key findings, "
            "a conclusion and source URLs."
        ),
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return str(result)
