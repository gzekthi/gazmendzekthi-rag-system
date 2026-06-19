from fastapi import FastAPI
from app.models import QueryRequest, QueryResponse
from app.services.rag import rag
from app.config import settings

app = FastAPI(title=settings.app_name, version="1.0.0")

@app.get("/")
def root():
    return {"message": settings.app_name, "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    return {"status": "ok", "collection": settings.collection_name}

@app.post("/ingest")
def ingest():
    return rag.ingest()

@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    return rag.answer(request.question, request.top_k)
