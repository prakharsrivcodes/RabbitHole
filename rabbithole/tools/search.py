from ddgs import DDGS


def web_search(query: str, max_results: int = 5) -> list[dict]:
    try:
        raw_results = DDGS().text(query, max_results=max_results)
    except Exception as e:
        raise RuntimeError(f"Web search failed: {e}") from e

    return [
        {
            "title": r.get("title", ""),
            "url": r.get("href", ""),
            "snippet": r.get("body", ""),
        }
        for r in raw_results
    ]