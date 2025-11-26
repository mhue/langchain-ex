# LangGraph Example

A simple example demonstrating LangGraph usage for building stateful agent workflows.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or create a `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

## Running the Example

```bash
python example.py
```

## What This Example Demonstrates

This example shows:

1. **State Management**: Using `TypedDict` to define the agent state with messages and iteration count
2. **Node Definition**: Creating nodes that process the state (`generate_response`, `refine_response`)
3. **Conditional Edges**: Using conditional logic to route between nodes based on state
4. **Graph Execution**: Compiling and running the graph with an initial state

## Graph Structure

```
Entry → generate → should_refine? → refine → should_refine? → END
                              ↓                        ↓
                            END                      END
```

The graph:
- Starts with a user question
- Generates an initial response
- Conditionally refines the response based on iteration count
- Ends when the response is complete

## Key Concepts

- **State**: The shared data structure that flows through the graph
- **Nodes**: Functions that process and modify the state
- **Edges**: Connections between nodes (can be conditional)
- **Compilation**: Converting the graph definition into an executable application

