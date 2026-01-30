from langchain_groq import ChatGroq
from langchain.agents import create_tool_calling_agent
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain.vectorstores.pgvector import PGVector
from langchain.embeddings import HuggingFaceEmbeddings
import os


# 1. Load your vector DB (RAG retrieval)
def get_vectorstore():
    connection_string = os.getenv("PGVECTOR_CONNECTION")
    collection = os.getenv("PGVECTOR_COLLECTION", "logs")

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    return PGVector(
        connection_string=connection_string,
        collection_name=collection,
        embedding_function=embeddings,
    )


# 2. Wrap retrieval as a LangChain tool
@tool
def retrieve_logs(query: str) -> str:
    """Retrieve relevant log chunks from the vector database."""
    vs = get_vectorstore()
    docs = vs.similarity_search(query, k=5)
    return "\n\n".join([d.page_content for d in docs])


# 3. Create the RAG agent
def create_log_agent():
    llm = ChatGroq(
        model="llama3-70b-8192",
        api_key=os.getenv("GROQ_API_KEY")
    )

    tools = [retrieve_logs]

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a log‑analysis assistant with access to a retrieval tool."),
        ("human", "{input}")
    ])

    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    return agent


# 4. Helper for main.py
def run_agent(query: str):
    agent = create_log_agent()
    return agent.invoke({"input": query})
