import os
from typing import Literal
from tavily import TavilyClient

# Define a function to search the web using Tavily

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def tavily_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
):
    """Run a web search"""
    return tavily_client.search(
        query,
        max_results=max_results,
        include_raw_content=include_raw_content,
        topic=topic,
    )


# Print a message's content, handling both string and Gemini-style block content.
def print_clean(message):
    """Print a message's content, handling both string and Gemini-style block content."""
    if isinstance(message.content, str):
        print(f"{message.type}: {message.content}")
    else:
        text_parts = [
            block["text"] for block in message.content
            if isinstance(block, dict) and block.get("type") == "text"
        ]
        if text_parts:
            print(f"{message.type}: {' '.join(text_parts)}")
        elif hasattr(message, "tool_calls") and message.tool_calls:
            for tc in message.tool_calls:
                print(f"{message.type} (tool call): {tc['name']}({tc['args']})")