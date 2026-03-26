from fastapi import APIRouter, UploadFile, File
from typing import List
from app.services.file_service import save_uploaded_files
from app.services.extraction_service import extract_text
from app.services.embedding_serivce import chunk_text, store_embeddings,clear_collection
from app.services.llm import generate_answer

router = APIRouter()

@router.post("/upload")
async def upload(files: List[UploadFile] = File(...)):
    clear_collection() 
    file_paths = save_uploaded_files(files)

    all_text = ""

    for path in file_paths:
        all_text += extract_text(path)

    chunks = chunk_text(all_text)
    store_embeddings(chunks)

    return {"message": "Files processed successfully"}

@router.get("/ask")
def ask(query: str):
    return {"answer": generate_answer(query)}