import logging

logger = logging.getLogger(__name__)


def fetch_market_data(sector: str) -> str:
    try:
        from duckduckgo_search import DDGS
        queries = [
            f"{sector} sector India trade opportunities 2024 2025",
            f"India {sector} export import market trends",
            f"{sector} industry India growth forecast",
        ]
        results_text = []

        with DDGS() as ddgs:
            for query in queries:
                try:
                    results = list(ddgs.text(query, max_results=4))
                    for r in results:
                        title = r.get("title", "")
                        body = r.get("body", "")
                        href = r.get("href", "")
                        results_text.append(f"**{title}**\n{body}\nSource: {href}\n")
                except Exception as e:
                    logger.warning(f"Search failed for query '{query}': {e}")

        if not results_text:
            return f"No live data found. Analyze {sector} sector in India based on general knowledge."

        return "\n---\n".join(results_text[:10])

    except Exception as e:
        logger.warning(f"Search service error: {e}")
        return f"Could not fetch live data. Please analyze {sector} sector in India based on general knowledge."