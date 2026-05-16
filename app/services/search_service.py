from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def search_similairty(query_embedding,chunk_embedding):
    similarites = cosine_similarity(
        [query_embedding],
        chunk_embedding
    )[0]
    ranked_results = sorted(
        enumerate(similarites ),
        key=lambda x: x[1],
        reverse=True
    )
    return ranked_results