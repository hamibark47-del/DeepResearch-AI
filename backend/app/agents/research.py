from app.prompts.research_prompt import RESEARCH_PROMPT
from app.services.llm import ask_llm


class ResearchAgent:

    async def research(self, topic: str):

        answer = ask_llm(

            RESEARCH_PROMPT,

            f"Research this topic:\n\n{topic}"

        )

        return {
            "topic": topic,
            "answer": answer
        }