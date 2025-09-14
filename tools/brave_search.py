import os
import requests

def brave_search(query: str) -> str:
    """Performs a web search using the Brave Search API.

    Args:
        query: The search query.

    Returns:
        A formatted string of search results, or an error message.
    """
    try:
        api_key = os.getenv("BRAVE_API_KEY")
        if not api_key:
            return "Error: BRAVE_API_KEY environment variable must be set."

        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": api_key,
        }
        params = {"q": query}

        response = requests.get(
            "https://api.search.brave.com/res/v1/web/search", 
            params=params, 
            headers=headers
        )
        response.raise_for_status()
        res = response.json()

        if 'web' not in res or 'results' not in res['web']:
            return f"No results found for query: {query}"

        # Format the results into a string for the LLM
        snippets = []
        for i, item in enumerate(res['web']['results'][:5]): # Limit to top 5
            snippets.append(f"[{i+1}] Title: {item['title']}\n" 
                            f"   Link: {item['url']}\n" 
                            f"   Snippet: {item['description'].replace('\n', ' ')}")
        
        return "\n---\n".join(snippets)

    except Exception as e:
        return f"Error performing Brave search: {e}"
