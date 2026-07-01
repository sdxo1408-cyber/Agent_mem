# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Import necessary libraries
from deepagents import create_deep_agent
from tools import tavily_search, print_clean

# Import the necessary backend
from deepagents.backends import CompositeBackend, StateBackend, FilesystemBackend


# Research Instructions
research_instructions = """You are an expert researcher. Your job is to conduct 
thorough research and then write a polished report.

You have access to an internet search tool as your primary means of gathering information.

## `tavily_search`
Use this to run an internet search for a given query. You can specify the max 
number of results to return, the topic, and whether raw content should be included.
"""
# Create the agent
agent = create_deep_agent(
    model="google_genai:gemini-2.5-flash",
    tools=[tavily_search],
    system_prompt=research_instructions,
    memory=["/memories/AGENTS.md"],
    backend=CompositeBackend(
        default=StateBackend(),  # everything else stays in-thread as before
        routes={
            "/memories/": FilesystemBackend(
                root_dir="./agent_memory",  # real folder on your Mac
                virtual_mode=True,
            ),
        },
    ),
)


if __name__ == "__main__":
    for chunk in agent.stream({
        "messages": [{"role": "user", "content": "Hey whats my name"}]
    },

    stream_mode="values",
    ):

        print_clean(chunk["messages"][-1])
        print()

