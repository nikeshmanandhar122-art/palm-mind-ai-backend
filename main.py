
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
import pymupdf
import uuid
from pydantic import BaseModel
from rag_pipeline import ask_question

from chunking import (
    fixed_size_chunking,
    recursive_chunking
)

from store_embeddings import store_embeddings


app = FastAPI(
    title="Palm Mind AI Backend",
    description="Document Ingestion and RAG API",
    version="1.0.0"
)
class ChatRequest(BaseModel):
    question: str
    session_id : str

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Palm Mind AI Backend"
    }

@app.post("/chat")
async def chat(request: ChatRequest):

    try:
        answer = ask_question(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "Running",
        "project": "Document Ingestion And RAG"
    }


# Document upload endpoint
@app.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    chunking_strategy: str = Form("recursive"),
    chunk_size: int = Form(100),
    overlap: int = Form(20)
):

    # Check filename
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    filename = file.filename.lower()

    # Read uploaded file
    contents = await file.read()

    # Step 1: Extract text
    if filename.endswith(".txt"):

        try:
            extracted_text = contents.decode("utf-8")

        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="Invalid txt encoding"
            )

    elif filename.endswith(".pdf"):

        try:
            pdf_document = pymupdf.open(
                stream=contents,
                filetype="pdf"
            )

            extracted_text = ""

            for page in pdf_document:
                extracted_text += page.get_text() + "\n"

            pdf_document.close()

        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Unable to read pdf file"
            )

    else:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    # Step 2: Check extracted text
    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in document"
        )

    # Step 3: Apply chunking strategy
    try:

        if chunking_strategy == "fixed":

            chunks = fixed_size_chunking(
                extracted_text,
                chunk_size,
                overlap
            )

        elif chunking_strategy == "recursive":

            chunks = recursive_chunking(
                extracted_text,
                chunk_size,
                overlap
            )

        else:
            raise HTTPException(
                status_code=400,
                detail="Invalid chunking strategy. Choose fixed or recursive."
            )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    # Step 4: Generate unique document ID
    document_id = str(uuid.uuid4())

    # Step 5: Store embeddings in Qdrant
    try:

        storage_result = store_embeddings(
            chunks=chunks,
            filename=file.filename,
            document_id=document_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to store embeddings: {str(e)}"
        )

    # Step 6: Return final response
    return {
        "document_id": document_id,
        "filename": file.filename,
        "chunking_strategy": chunking_strategy,
        "total_characters": len(extracted_text),
        "total_chunks": len(chunks),
        "storage": storage_result
    }
