# UCL Football RAG System

A Retrieval-Augmented Generation project about real UEFA Champions League clubs: Real Madrid, Manchester City, Inter, Paris Saint-Germain, Arsenal and Bayern Munich.

The knowledge base uses real historical Champions League facts verified up to the 2024-25 season. It is designed as a university-friendly version of the original local RAG architecture, but it is easier to run and test.

## What this project contains

- FastAPI backend
- ChromaDB vector database
- SentenceTransformers embeddings
- Markdown knowledge base with real Champions League facts
- Optional Ollama LLM generation
- Docker Compose with API, PostgreSQL and MinIO
- Airflow DAG skeleton
- Validation script
- CLI query tool

## Folder structure

```text
ucl-rag-system/
  app/
    main.py
    config.py
    models.py
    services/
      rag.py
      text.py
  data/champions_league_docs/
  scripts/
    ingest.py
    query.py
  validation/
  airflow/dags/
  docker-compose.yml
  Dockerfile
  requirements.txt
  README.md
```

## Run locally without Docker

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/ingest.py
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Use the `/query` endpoint with:

```json
{
  "question": "Which selected team has the most Champions League titles?",
  "top_k": 5
}
```

## Run with Docker

```bash
docker compose up --build -d
```

Then ingest documents:

```bash
docker exec -it ucl-rag-api python scripts/ingest.py
```

Open:

```text
http://localhost:8000/docs
```

## Example questions

- Which selected team has the most Champions League titles?
- How many Champions League titles does Real Madrid have?
- What happened in the 2023 final between Manchester City and Inter?
- Which selected club had not won the Champions League by the end of 2024-25?
- When did PSG win its first Champions League?
- Compare Inter and Arsenal in the Champions League.

## Optional: use Ollama for generated answers

By default, the project returns extractive RAG answers so it works even without a local LLM.

To use Ollama:

```bash
ollama pull llama3
```

Create `.env` from `.env.example` and set:

```text
USE_OLLAMA=true
OLLAMA_MODEL=llama3
```

Restart the API.

## Notes for presentation

This project shows the RAG pipeline:

```text
User question
  -> embedding model
  -> ChromaDB similarity search
  -> top football documents
  -> answer generation / extractive response
  -> sources returned to the user
```

The system avoids hallucination by answering from retrieved club documents and returning sources.
