import requests

def duckduckgo_lookup(query: str) -> str:
    """Gets a quick summary or definition from DuckDuckGo's Instant Answer API.

    Args:
        query: The topic to look up.

    Returns:
        A formatted string of the instant answer, or an error message.
    """
    try:
        params = {
            "q": query,
            "format": "json",
            "no_html": 1,
            "skip_disambig": 1,
        }
        response = requests.get("https://api.duckduckgo.com/", params=params)
        response.raise_for_status()
        res = response.json()

        if not res.get("AbstractText"):
            return f"No instant answer found for: {query}"

        result = (
            f"Title: {res.get('Heading', 'N/A')}\n"
            f"Category: {res.get('Entity', 'N/A')}\n"
            f"URL: {res.get('AbstractURL', 'N/A')}\n"
            f"Summary: {res.get('AbstractText', 'N/A')}"
        )
        return result

    except Exception as e:
        return f"Error using DuckDuckGo lookup: {e}"
