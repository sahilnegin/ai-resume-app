from sqlalchemy import text
from app.config.db import engine

def search_similar_resumes(query_embedding):

    query = text("""
        SELECT
            id,
            file_name,
            content,
            embedding <-> CAST(:embedding AS vector) AS distance
        FROM resumes
        ORDER BY distance
        LIMIT 5;
    """)

    with engine.connect() as conn:

        results = conn.execute(
            query,
            {
                "embedding": str(query_embedding)
            }
        )

        return results.fetchall()