from app.services.llm import ask_llm
from app.agents.web_search import WebSearchAgent
from app.tools.webpage_reader import WebPageReader


class ResearchAgent:

    def __init__(self):
        self.web_search = WebSearchAgent()
        self.web_reader = WebPageReader()

    async def research(self, topic: str):

        print("🔥 RESEARCH AGENT IS RUNNING 🔥")

        # Step 1: Search the web
        web_results = await self.web_search.search(topic)

        print("=" * 80)
        print("SEARCH RESULTS:")
        print(web_results)
        print("=" * 80)

        # Step 2: Read top webpages
        context = ""

        for result in web_results[:3]:

            title = result.get("title", "")
            url = result.get("href", "")

            if not url:
                continue

            print(f"\nReading URL: {url}")

            webpage_content = self.web_reader.read(url)

            print("CONTENT LENGTH:", len(webpage_content))
            print(webpage_content[:300])

            if webpage_content.startswith("Error"):
                continue

            context += f"""
==========================================
TITLE:
{title}

URL:
{url}

CONTENT:
{webpage_content}

==========================================

"""

        print("=" * 80)
        print("FINAL CONTEXT LENGTH:", len(context))
        print("=" * 80)

        # Step 3: System Prompt
        system_prompt = """
You are an expert Deep Research AI Agent.

You ALWAYS receive webpage content.

Never say:
- "There is no webpage content."
- "No information was provided."

Your job is to extract information ONLY from the provided webpage content.

Write a detailed professional report.

Use headings:
- Introduction
- Key Findings
- Latest Developments
- Applications
- Challenges
- Future Scope
- Conclusion
"""

        # Step 4: User Prompt
        user_prompt = f"""
You are given real webpage content collected from the internet.

TOPIC:
{topic}

Below is the webpage content:

{context}

Instructions:

- Read every webpage carefully.
- Combine information from all webpages.
- Do NOT ignore the context.
- Never say webpage content is missing.
- Write a professional research report.

"""

        # Step 5: Ask LLM
        answer = ask_llm(system_prompt, user_prompt)

        return {
            "answer": answer
        }