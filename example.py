"""
Simple LangGraph example demonstrating a basic agent workflow.

This example creates a simple graph with two nodes:
1. A node that generates a response
2. A node that checks if the response needs refinement

Run with: python example.py
Make sure to set OPENAI_API_KEY in your environment or .env file
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import operator
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Define the state schema
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    iteration_count: int


# Initialize the LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)


def generate_response(state: AgentState) -> AgentState:
    """Generate a response based on the user's message."""
    print("🤖 Generating response...")
    
    # Get the last user message
    user_message = state["messages"][-1]
    
    # Generate response using LLM
    response = llm.invoke([user_message])
    
    return {
        "messages": [response],
        "iteration_count": state["iteration_count"] + 1
    }


def should_refine(state: AgentState) -> str:
    """Decide whether to refine the response or end."""
    iteration = state["iteration_count"]
    
    # Simple logic: refine once, then end
    if iteration < 2:
        print("✨ Response needs refinement...")
        return "refine"
    else:
        print("✅ Response is complete!")
        return "end"


def refine_response(state: AgentState) -> AgentState:
    """Refine the generated response."""
    print("🔧 Refining response...")
    
    # Get all messages
    messages = state["messages"]
    
    # Ask LLM to improve the last response
    refinement_prompt = HumanMessage(
        content="Please improve and expand on your previous response. Make it more detailed and helpful."
    )
    
    # Include previous messages for context
    all_messages = messages + [refinement_prompt]
    refined_response = llm.invoke(all_messages)
    
    return {
        "messages": [refined_response],
        "iteration_count": state["iteration_count"] + 1
    }


# Build the graph
def create_agent_graph():
    """Create and return the LangGraph agent."""
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("generate", generate_response)
    workflow.add_node("refine", refine_response)
    
    # Set entry point
    workflow.set_entry_point("generate")
    
    # Add conditional edge from generate
    workflow.add_conditional_edges(
        "generate",
        should_refine,
        {
            "refine": "refine",
            "end": END
        }
    )
    
    # Add edge from refine back to generate
    workflow.add_conditional_edges(
        "refine",
        should_refine,
        {
            "refine": "refine",
            "end": END
        }
    )
    
    return workflow.compile()


def main():
    """Run the example."""
    print("=" * 50)
    print("LangGraph Example")
    print("=" * 50)
    print()
    
    # Create the graph
    app = create_agent_graph()
    
    # Initial state
    initial_state = {
        "messages": [HumanMessage(content="What is LangGraph?")],
        "iteration_count": 0
    }
    
    print("📝 User question: What is LangGraph?")
    print()
    
    # Run the graph
    final_state = app.invoke(initial_state)
    
    print()
    print("=" * 50)
    print("Final Response:")
    print("=" * 50)
    print(final_state["messages"][-1].content)
    print()
    print(f"Total iterations: {final_state['iteration_count']}")


if __name__ == "__main__":
    main()

