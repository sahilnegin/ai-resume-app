from sqlalchemy import text
from app.config.db import engine

def store_embedding(file_name, content, embedding):

    query = text("""
        INSERT INTO resumes (
            file_name,
            content,
            embedding
        )
        VALUES (
            :file_name,
            :content,
            :embedding
        )
    """)

    with engine.connect() as conn:

        conn.execute(
            query,
            {
                "file_name": file_name,
                "content": content,
                "embedding": str(embedding)
            }
        )

        conn.commit()