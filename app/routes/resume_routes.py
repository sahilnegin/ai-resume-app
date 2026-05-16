from fastapi import APIRouter, UploadFile, File, Body
import fitz

from app.utils.text_cleaner import clean_text
from app.services.chunk_services import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.search_service import search_similairty
from app.services.vector_store import store_embedding
from app.services.vector_search import search_similar_resumes
from app.services.rag_service import generate_rag_response
from app.services.ats_service import calculate_similaity_score
from app.services.skill_extractor import extract_skills



router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    # Read uploaded PDF
    contents = await file.read()

    # Open PDF
    pdf = fitz.open(stream=contents, filetype="pdf")

    extracted_text = ""

    # Extract text page-by-page
    for page in pdf:
        extracted_text += page.get_text()

    # Clean extracted text
    cleaned_text = clean_text(extracted_text)

    # Split into chunks
    chunks = chunk_text(cleaned_text)

    # Store embeddings in DB
    for chunk in chunks:

        embedding = generate_embeddings(chunk)

        store_embedding(
            file.filename,
            chunk,
            embedding
        )

    # Generate preview embedding
    first_chunk_embedding = generate_embeddings(chunks[0])

    return {
        "message": "Resume stored successfully",
        "filename": file.filename,
        "total_chunks": len(chunks),
        "embedding_dimension": len(first_chunk_embedding),
        "sample_chunk": chunks[0]
    }


@router.post("/test-search")
def test_search(data: dict = Body(...)):

    query = data["query"]

    sample_chunks = [
        "Experienced React and FastAPI developer",
        "Expert in Docker and Kubernetes",
        "Frontend engineer skilled in JavaScript"
    ]

    chunk_embeddings = [
        generate_embeddings(chunk)
        for chunk in sample_chunks
    ]

    query_embedding = generate_embeddings(query)

    results = search_similarity(
        query_embedding,
        chunk_embeddings
    )

    ranked_chunks = [
        {
            "chunk": sample_chunks[idx],
            "score": float(score)
        }
        for idx, score in results
    ]

    return {
        "query": query,
        "results": ranked_chunks
    }


@router.post("/search-resumes")
def search_resumes(data: dict = Body(...)):

    query = data["query"]
    query_embedding = generate_embeddings(query)

    # Search DB
    results = search_similar_resumes(query_embedding)

    formatted_results = []

    for row in results:

        formatted_results.append({
            "id": row.id,
            "file_name": row.file_name,
            "content": row.content[:300],
            "distance": float(row.distance)
        })

    return {
        "query": query,
        "matches": formatted_results
    }



@router.post("/ask-resume")
def ask_resume(data: dict = Body(...)):

    query = data["query"]

    
    query_embedding = generate_embeddings(query)

    
    results = search_similar_resumes(query_embedding)

    
    retrieved_chunks = [
        row.content
        for row in results
    ]

    
    answer = generate_rag_response(
        query,
        retrieved_chunks
    )

    return {
        "query": query,
        "retrieved_chunks": retrieved_chunks,
        "answer": answer
    }


@router.post("/match-resume")
async def match_resume(
    file: UploadFile = File(...),
    job_description: str = Body(...)
):

    # Read resume PDF
    contents = await file.read()

    pdf = fitz.open(
        stream=contents,
        filetype="pdf"
    )

    extracted_text = ""

    for page in pdf:
        extracted_text += page.get_text()

    # Clean resume text
    cleaned_resume = clean_text(extracted_text)

    # Generate embeddings
    resume_embedding = generate_embeddings(
        cleaned_resume
    )

    job_embedding = generate_embeddings(
        job_description
    )

    # Semantic score
    similarity_score = calculate_similaity_score(
        resume_embedding,
        job_embedding
    )

    # Skill extraction
    resume_skills = extract_skills(
        cleaned_resume
    )

    jd_skills = extract_skills(
        job_description
    )

    matched_skills = list(
        set(resume_skills) &
        set(jd_skills)
    )

    missing_skills = list(
        set(jd_skills) -
        set(resume_skills)
    )

    return {
        "ats_score": similarity_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": resume_skills,
        "job_description_skills": jd_skills
    }