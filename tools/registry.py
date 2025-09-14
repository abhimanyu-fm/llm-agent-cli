import json
from .web_search import web_search
from .brave_search import brave_search
from .duckduckgo_lookup import duckduckgo_lookup

# A mapping of tool names to their actual functions
AVAILABLE_TOOLS = {
    "web_search": web_search,
    "brave_search": brave_search,
    "duckduckgo_lookup": duckduckgo_lookup,
}

# The tool definitions that the LLM will see
TOOL_DEFINITIONS = [
    {
        "name": "web_search",
        "description": "Performs a general web search using the Google Search engine to find up-to-date information, news, and a variety of sources.",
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
    },
    {
        "name": "brave_search",
        "description": "Performs a general web search using the privacy-focused Brave Search engine. Use for finding current information, news, and multiple perspectives.",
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
    },
    {
        "name": "duckduckgo_lookup",
        "description": "Provides a quick summary or definition of a specific topic, person, or place. Best for encyclopedia-style lookups or simple facts. Not for news.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The single topic, person, or place to look up.",
                }
            },
            "required": ["query"],
        },
    }
]

def get_tool_definitions_prompt():
    """Returns a formatted string of tool definitions for the system prompt."""
    return json.dumps(TOOL_DEFINITIONS, indent=2)
