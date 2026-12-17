from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from rag import process_pdf, ask_question
import os
import shutil
from uuid import uuid4

app = FastAPI(title="RAG PDF Chatbot")

os.makedirs("uploads", exist_ok=True)

class Question(BaseModel):
    question: str = Field(min_length=1)

@app.get("/")
def home():
    return {"message": "PDF Chatbot is running"}

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDFs are allowed")

    path = f"uploads/{uuid4()}.pdf"

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    try:
        chunks = process_pdf(path)
    except Exception:
        raise HTTPException(500, "Failed to process PDF")

    return {
        "message": "PDF processed successfully",
        "filename": file.filename,
        "chunks": chunks
    }

@app.post("/ask")
def ask(data: Question):
    try:
        answer = ask_question(data.question)
        return {"answer": answer}
    except Exception:
        raise HTTPException(500, "Failed to generate answer")
