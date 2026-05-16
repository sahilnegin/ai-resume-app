from fastapi import FastAPI
from app.services.llm_services import ask_llm
from app.routes.resume_routes import router as resume_router


app = FastAPI()
app.include_router(resume_router)

@app.get("/")
def home():
    return {"message": "AI Resume Engine Running"}


@app.post("/ask-llm")
def ask_question():
    response = ask_llm("What is prompting for hinge")
    return {"response":response}