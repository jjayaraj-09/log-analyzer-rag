#tools
from src.ingestion.vector_ingest import insert_log_embedding
from src.retrieval.vector_search import search_similar_logs


@Tool
def store_embedding_tool(source: str, content: str, embedding: list):
    insert_log_embedding(source, content, embedding)
    return "Embedding stored successfully"



@Tool
def semantic_search_tool(query_embedding: list, limit: int = 5):
    results = search_similar_logs(query_embedding, limit)
    return results
