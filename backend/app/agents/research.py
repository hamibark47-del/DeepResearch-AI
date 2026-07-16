from app.services.llm import ask_llm
from app.agents.web_search import WebSearchAgent


class ResearchAgent:

    def __init__(self):
        self.web_search = WebSearchAgent()

    async def research(self, topic: str):

        # Search the internet
        web_results = await self.web_search.search(topic)

        # Prepare context from search results
        context = ""

        for result in web_results:

            title = result.get("title", "")
            body = result.get("body", "")

            context += f"""
Title: {title}
Content: {body}

"""

        # User prompt
        user_prompt = f"""
Use the following web search results to answer the user's question.

Web Search Results:

{context}

User Topic:

{topic}

Write a detailed professional research report with proper headings.
"""

        # System prompt
        system_prompt = """
You are an expert AI Research Assistant.
Always use the provided web search results.
Write accurate, professional and detailed answers.
"""

        # Call LLM
        answer = ask_llm(system_prompt, user_prompt)

        return {
            "topic": topic,
            "sources": web_results,
            "answer": answer
        }