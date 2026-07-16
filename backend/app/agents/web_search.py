from app.tools.web_search import search_web


class WebSearchAgent:

    async def search(self, topic: str):

        results = search_web(topic)

        return results
    