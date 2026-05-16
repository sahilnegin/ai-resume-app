from app.services.llm_services import ask_llm

def generate_rag_response(query, context_chunks):

    context = "\n\n".join(context_chunks)

    prompt = f"""
    You are an AI recruitment assistant.

    Answer the user's question ONLY using the provided resume context.

    Resume Context:
    {context}

    User Question:
    {query}

    If the answer is not found in the context,
    say:
    "I could not find relevant information."
    """

    response = ask_llm(prompt)

    return response