from ddgs import DDGS

MAX_RESULTS = 5


def get_results(query: str, max_results: int = MAX_RESULTS):
    """
    Perform a web search using DuckDuckGo and return a list of results.
    Each result is a dict with 'title', 'url', and 'snippet'.
    """
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, region='wt-wt', safesearch='Moderate', timelimit='m', max_results=max_results):
            results.append({
                "title": r.get("title"),
                "url": r.get("href"),
                "snippet": r.get("body")
            })
    return results