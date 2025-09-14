import json
from .web_search import web_search

# A mapping of tool names to their actual functions
AVAILABLE_TOOLS = {
    "web_search": web_search,
}

# The tool definitions that the LLM will see
TOOL_DEFINITIONS = [
    {
        "name": "web_search",
        "description": "Performs a web search to find up-to-date information on a given topic.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to find information about.",
                }
            },
            "required": ["query"],
        },
    }
]

def get_tool_definitions_prompt():
    """Returns a formatted string of tool definitions for the system prompt."""
    return json.dumps(TOOL_DEFINITIONS, indent=2)
