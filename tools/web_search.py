import os
from googleapiclient.discovery import build

def web_search(query: str) -> str:
    """Performs a web search using the Google Custom Search API.

    Args:
        query: The search query.

    Returns:
        A formatted string of search results, or an error message.
    """
    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        cse_id = os.getenv("GOOGLE_CSE_ID")

        if not api_key or not cse_id:
            return ("Error: GOOGLE_API_KEY and GOOGLE_CSE_ID environment "
                    "variables must be set.")

        service = build("customsearch", "v1", developerKey=api_key)
        res = service.cse().list(q=query, cx=cse_id, num=5).execute()

        if 'items' not in res:
            return f"No results found for query: {query}"

        # Format the results into a string for the LLM
        snippets = []
        for i, item in enumerate(res['items']):
            snippets.append(f"[{i+1}] Title: {item['title']}\n" 
                            f"   Link: {item['link']}\n" 
                            f"   Snippet: {item['snippet'].replace('\n', ' ')}")
        
        return "\n---\n".join(snippets)

    except Exception as e:
        return f"Error performing web search: {e}"
