from sklearn.metrics.pairwise import cosine_similarity

def calculate_similaity_score(
        resume_embedding,
        job_embedding
):
    similarity = cosine_similarity(
        [resume_embedding],
        [job_embedding]
    )[0][0]
    score = round(similarity*100,2)
    return score
