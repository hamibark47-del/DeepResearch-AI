from app.services.llm import ask_llm
from app.tools.source_ranker import SourceRanker
from app.tools.context_builder import build_context
from app.tools.async_reader import AsyncReader
from app.agents.web_search import WebSearchAgent
from app.tools.webpage_reader import WebPageReader


class ResearchAgent:

    def __init__(self):

        self.web_search = WebSearchAgent()
        self.web_reader = WebPageReader()

        self.source_ranker = SourceRanker()
        self.async_reader = AsyncReader()

    async def research(self, topic: str):

        print("\n🔥 RESEARCH AGENT STARTED 🔥")

        # =====================================================
        # STEP 1 : SEARCH
        # =====================================================

        web_results = await self.web_search.search(topic)

        print("=" * 80)
        print("SEARCH RESULTS")
        print("=" * 80)

        for index, item in enumerate(web_results, start=1):

            print(f"{index}. {item.get('title')}")
            print(item.get("href"))
            print()

        # =====================================================
        # STEP 2 : RANK SOURCES
        # =====================================================

        ranked_results = self.source_ranker.rank(web_results)

        print("=" * 80)
        print("TOP RANKED SOURCES")
        print("=" * 80)

        for result in ranked_results[:5]:

            print(result.get("title"))
            print(result.get("href"))
            print()

        # =====================================================
        # STEP 3 : READ ARTICLES (ASYNC)
        # =====================================================

        articles = await self.async_reader.read_multiple(
            self.web_reader,
            ranked_results[:5]
        )

        print("=" * 80)
        print("VALID ARTICLES :", len(articles))
        print("=" * 80)

        # =====================================================
        # STEP 4 : BUILD CONTEXT
        # =====================================================

        context = build_context(articles)

        print("=" * 80)
        print("CONTEXT LENGTH :", len(context))
        print("=" * 80)

        # =====================================================
        # STEP 5 : PROMPTS
        # =====================================================

        system_prompt = """
You are DeepResearch AI.

You are a senior research analyst.

Rules:

1. Use ONLY the supplied context.

2. Never hallucinate.

3. Never invent facts.

4. Merge information from all sources.

5. Remove duplicated information.

6. Cite sources like
(Source 1),
(Source 2)

7. Use professional markdown.

Output format:

# Executive Summary

# Introduction

# Key Findings

# Latest Developments

# Applications

# Challenges

# Future Scope

# Conclusion

# References

Reference format:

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

Collected Context

{context}

Instructions

Write a complete professional research report.

Compare information across all sources.

Avoid repetition.

Mention source numbers throughout the report.

Generate a References section at the end.
"""
                # =====================================================
        # STEP 6 : GENERATE RESEARCH REPORT
        # =====================================================

        print("\n🤖 GENERATING RESEARCH REPORT...\n")

        answer = ask_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt
        )

        print("✅ RESEARCH COMPLETED")

        # =====================================================
        # STEP 7 : RETURN
        # =====================================================

        return {
            "answer": answer,
            "articles_read": len(articles),
            "context_length": len(context),
            "sources": [
                {
                    "title": article["title"],
                    "url": article["url"],
                }
                for article in articles
            ],
        }