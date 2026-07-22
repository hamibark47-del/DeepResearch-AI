from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent
from app.agents.summarizer import SummarizerAgent


planner = PlannerAgent()
researcher = ResearchAgent()
summarizer = SummarizerAgent()


async def perform_research(topic: str):

    # Step 1: Create Plan
    plan = await planner.create_plan(topic)

    # Step 2: Research
    research = await researcher.research(topic)

    # Step 3: Summarize
    summary = await summarizer.summarize(research["answer"])

    return {
        "topic": topic,
        "plan": plan["steps"],
        "research": research["answer"],
        "summary": summary,
        "articles_read": research["articles_read"],
        "context_length": research["context_length"],
    }