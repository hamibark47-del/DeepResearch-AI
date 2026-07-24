from app.services.llm import ask_llm
from app.tools.source_ranker import SourceRanker
from app.agents.web_search import WebSearchAgent
from app.tools.webpage_reader import WebPageReader
from app.tools.context_builder import build_context


class ResearchAgent:

   def __init__(self):
    self.web_search = WebSearchAgent()
    self.web_reader = WebPageReader()
    self.source_ranker = SourceRanker()
    async def research(self, topic: str):

        print("\n🔥 RESEARCH AGENT STARTED 🔥")

        # ==========================
        # STEP 1 : SEARCH
        # ==========================

        web_results = await self.web_search.search(topic)
       

        print("=" * 80)
        print("SEARCH RESULTS")
        print("=" * 80)

        for i, item in enumerate(web_results, start=1):
            print(f"{i}. {item.get('title')}")
            print(item.get("href"))
            print()

        articles = []
        visited_urls = set()

        # ==========================
        # STEP 2 : READ WEBPAGES
        # ==========================

        for result in web_results:

            title = result.get("title", "").strip()
            url = result.get("href", "").strip()

            if not url:
                continue

            if url in visited_urls:
                continue

            visited_urls.add(url)

            print(f"\n🌍 Reading: {url}")

            content = self.web_reader.read(url)

            if not content:
                print("❌ Empty Page")
                continue

            if content.startswith("Error"):
                print(content)
                continue

            if len(content) < 400:
                print("⚠️ Skipped (Too Short)")
                continue

            print("✅ Accepted")
            print("Length :", len(content))

            articles.append(
                {
                    "title": title,
                    "url": url,
                    "content": content,
                }
            )

            # Enough good articles
            if len(articles) == 5:
                break

        # ==========================
        # STEP 3 : BUILD CONTEXT
        # ==========================

        print("\n" + "=" * 80)
        print("📚 BUILDING CONTEXT")
        print("=" * 80)

        context = build_context(articles)

        print("Context Length :", len(context))

        # ==========================
        # STEP 4 : PROMPTS
        # ==========================

        system_prompt = """
You are DeepResearch AI.

You are a professional research analyst.

Rules:

1. Use ONLY the supplied context.

2. Never hallucinate.

3. Never invent facts.

4. Never mention that context is missing.

5. Merge information from every article.

6. Remove duplicate information.

7. Explain concepts in simple but professional language.

8. Every important statement should mention
(Source 1), (Source 2) etc.

9. Use markdown.

Output Format

# Executive Summary

# Introduction

# Key Findings

# Latest Developments

# Applications

# Challenges

# Future Scope

# Conclusion

# References

References format:

Source 1
Title:
URL:

Source 2
Title:
URL:
"""

        user_prompt = f"""
Research Topic

{topic}

Below is the collected web context.

----------------------------

{context}

----------------------------

Instructions

Create a detailed research report.

Compare information across sources.

Avoid repetition.

Mention source numbers inside the report.

At the end generate References section using every source.
"""

        # ==========================
        # STEP 5 : LLM
        # ==========================

        print("\n🤖 Generating Research Report...\n")

        answer = ask_llm(system_prompt, user_prompt)

        print("✅ Research Completed")

        return {
    "answer": answer,
    "articles_read": len(articles),
    "context_length": len(context),
}