import shutil
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Document

from app.document_processor import extract_text_from_pdf, extract_text_from_docx

from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field

from app.RAG import ask_question

from app.text_chunks import split_text_into_chunks
from app.embedding_service import get_embedding_model
from app.vector_store import store_document_chunks


class QuestionRequest(BaseModel):
    document_id: int
    question: str = Field(min_length=1)


app = FastAPI(
    title="AI Legal Document Assistant",
    description="AI-powered legal document analysis and contract assistant",
    version="1.0.0",
)

UPLOAD_DIR = Path(__file__).resolve().parents[1] / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def hello():
    return {"message": "Hello to AI Legal Document Assistant"}


@app.get("/running")
def run_check():
    return {"status": "running", "application": "AI Legal Document Assistant"}


@app.post("/documents/upload")
def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):

    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400, detail="Only PDF and DOCX files are allowed"
        )

    file_path = UPLOAD_DIR / file.filename

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if file_extension == ".pdf":
        extracted_text = extract_text_from_pdf(file_path)

    elif file_extension == ".docx":
        extracted_text = extract_text_from_docx(file_path)

    new_document = Document(
        filename=file.filename,
        file_path=str(file_path),
        file_type=file_extension.replace(".", ""),
        extracted_text=extracted_text,
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    chunks = split_text_into_chunks(extracted_text)

    embedding_model = get_embedding_model()

    stored_count = store_document_chunks(
        document_id=new_document.id,
        filename=new_document.filename,
        chunks=chunks,
        embedding_model=embedding_model,
    )

    return {
        "message": "Document uploaded successfully",
        "document_id": new_document.id,
        "filename": new_document.filename,
        "file_type": new_document.file_type,
        "chunks_stored": stored_count,
    }


@app.post("/ask")
def document_question(request: QuestionRequest, db: Session = Depends(get_db)):

    document = db.query(Document).filter(Document.id == request.document_id).first()

    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    result = ask_question(question=request.question, document_id=request.document_id)

    return result
