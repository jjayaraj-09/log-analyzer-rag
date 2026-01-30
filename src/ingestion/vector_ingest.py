
#vector ingest
from database.db import get_connection

def insert_log_embedding(source, content, embedding):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO log_embeddings (source, content, embedding)
        VALUES (%s, %s, %s)
        """,
        (source, content, embedding)
    )

    conn.commit()
    cur.close()
    conn.close()
