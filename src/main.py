from src.app import app

# For uvicorn:
# uvicorn src.main:app --reload


from src.core.loader import load_all_logs
from src.core.log_parser import parse_log_line
from src.agent.agent import create_log_agent
from src.agent.tools import store_embedding_tool, semantic_search_tool

# choose your LLM client
# llm = ...

def main():
    # 1. Register tools
    tools = [
        store_embedding_tool,
        semantic_search_tool
    ]

    # 2. Create the agent
    agent = create_log_agent(tools, llm)

    # 3. Load logs
    raw_logs = load_all_logs()

    # 4. Parse logs
    parsed_logs = [parse_log_line(line) for line in raw_logs]

    # 5. Process each log with the agent
    for entry in parsed_logs:
        # This is where your LLM analyzes the log AND stores embeddings
        # agent.run(f"Analyze this log and store its embedding: {entry}")
        agent.invoke({"input": user_prompt})

    print("Log analyzer with RAG is running")

if __name__ == "__main__":
    main()
