from duckduckgo_search import DDGS


def search_web(query: str):

    results = []

    with DDGS() as ddgs:

        search_results = ddgs.text(
            query,
            max_results=10
        )

        for item in search_results:

            results.append(
                {
                    "title": item.get("title", ""),
                    "href": item.get("href", ""),
                    "body": item.get("body", ""),
                }
            )

    return results