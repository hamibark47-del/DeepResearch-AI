from datetime import datetime

from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent
from app.agents.summarizer import SummarizerAgent

from app.tools.report_parser import parse_report


planner = PlannerAgent()
researcher = ResearchAgent()
summarizer = SummarizerAgent()


async def perform_research(topic: str):

    # ==========================
    # STEP 1 : Planning
    # ==========================

    plan = await planner.create_plan(topic)

    # ==========================
    # STEP 2 : Research
    # ==========================

    research = await researcher.research(topic)

    # ==========================
    # STEP 3 : Parse Report
    # ==========================

    report = parse_report(research["answer"])

    # ==========================
    # STEP 4 : Summary
    # ==========================

    summary = await summarizer.summarize(research["answer"])

    # ==========================
    # STEP 5 : Final Response
    # ==========================

    return {

        "topic": topic,

        "plan": plan["steps"],

        "report": report,

        "summary": summary,

        "metadata": {

            "articles_read": research["articles_read"],

            "context_length": research["context_length"],

            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        }

    }