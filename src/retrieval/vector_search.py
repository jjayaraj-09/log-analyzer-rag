#vector_search.py

from database.db import get_connection

def search_similar_logs(query_embedding, limit=5):
    """
    Performs a semantic similarity search using pgvector.
    query_embedding: list[float] of length 1536
    limit: number of results to return
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT 
            id,
            source,
            content,
            1 - (embedding <=> %s) AS similarity
        FROM log_embeddings
        ORDER BY embedding <=> %s
        LIMIT %s;
        """,
        (query_embedding, query_embedding, limit)
    )

    rows = cur.fetchall()
    cur.close()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "source": row[1],
            "content": row[2],
            "similarity": float(row[3])
        })

    return results
