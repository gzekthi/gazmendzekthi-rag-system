from typing import List, Dict
import requests
import chromadb
from chromadb.config import Settings as ChromaSettings
from sentence_transformers import SentenceTransformer

from app.config import settings
from app.services.text import read_markdown_files, chunk_text

class UCLRAG:
    def __init__(self):
        self.embedder = SentenceTransformer(settings.embedding_model)
        self.client = chromadb.PersistentClient(path=settings.chroma_path, settings=ChromaSettings(anonymized_telemetry=False))
        self.collection = self.client.get_or_create_collection(name=settings.collection_name)

    def ingest(self) -> Dict:
        docs = read_markdown_files(settings.docs_path)
        ids, texts, metadatas, embeddings = [], [], [], []
        for doc in docs:
            chunks = chunk_text(doc["text"])
            for i, chunk in enumerate(chunks):
                doc_id = f"{doc['metadata'].get('id', doc['metadata'].get('file'))}_{i}"
                ids.append(doc_id)
                texts.append(chunk)
                meta = dict(doc["metadata"])
                meta["chunk_index"] = i
                metadatas.append(meta)
        if not texts:
            return {"status": "empty", "chunks": 0}
        embeddings = self.embedder.encode(texts, normalize_embeddings=True).tolist()
        self.collection.upsert(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)
        return {"status": "ok", "documents": len(docs), "chunks": len(texts)}

    def retrieve(self, question: str, top_k: int = 5) -> Dict:
        query_embedding = self.embedder.encode([question], normalize_embeddings=True).tolist()[0]
        return self.collection.query(query_embeddings=[query_embedding], n_results=top_k)

    def answer(self, question: str, top_k: int = 5) -> Dict:
        result = self.retrieve(question, top_k)
        docs = result.get("documents", [[]])[0]
        metas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]
        ids = result.get("ids", [[]])[0]
        context = "\n\n".join([f"Source {i+1}: {doc}" for i, doc in enumerate(docs)])
        if not docs:
            answer = "The knowledge base does not contain enough information."
        elif settings.use_ollama:
            answer = self._generate_with_ollama(question, context)
        else:
            answer = self._extractive_answer(question, docs)
        sources = []
        for i, meta in enumerate(metas):
            sources.append({
                "document_id": ids[i],
                "file": meta.get("file", "unknown"),
                "club": meta.get("club", "unknown"),
                "score": float(distances[i]) if i < len(distances) else None,
                "text_preview": docs[i][:250] + ("..." if len(docs[i]) > 250 else ""),
            })
        return {"answer": answer, "sources": sources, "used_context": context}

    def _extractive_answer(self, question: str, docs: List[str]) -> str:
        joined = "\n\n".join(docs[:3])
        return (
            "Based on the retrieved Champions League knowledge base, here is the relevant information:\n\n"
            f"{joined}\n\n"
            "Note: USE_OLLAMA=false, so this is an extractive RAG answer. Set USE_OLLAMA=true and run Ollama for a generated answer."
        )

    def _generate_with_ollama(self, question: str, context: str) -> str:
        prompt = f"""You are a football assistant. Answer only using the context. If the context is not enough, say that the knowledge base does not contain enough information.

Context:
{context}

Question: {question}
Answer:"""
        response = requests.post(
            f"{settings.ollama_base_url}/api/generate",
            json={"model": settings.ollama_model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        return response.json().get("response", "No answer generated.").strip()

rag = UCLRAG()
