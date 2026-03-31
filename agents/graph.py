import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI

# Load env immediately to ensure keys are available
load_dotenv()

from agents.tools import system_tools

def get_agent_graph():
    """Initializes the multi-agent graph with tools."""
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro", 
        temperature=0.2,
        # The key is loaded from the environment variable GOOGLE_API_KEY
    )
    # The prebuilt react agent acts as the primary orchestrator handling routing to tool-agents
    graph = create_react_agent(llm, tools=system_tools)
    return graph

def run_agent(query: str):
    """Executes a query against the agent graph."""
    graph = get_agent_graph()
    inputs = {"messages": [HumanMessage(content=query)]}
    result = graph.invoke(inputs)
    return result["messages"][-1].content
