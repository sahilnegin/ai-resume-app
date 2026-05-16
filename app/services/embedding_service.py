from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def generate_embeddings(text:str):
    embeddings = embedding_model.encode(text)
    return embeddings.tolist()


