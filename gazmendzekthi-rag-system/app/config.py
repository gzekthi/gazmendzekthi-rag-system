import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "UCL Football RAG System")
    chroma_path: str = os.getenv("CHROMA_PATH", "./chroma_db")
    docs_path: str = os.getenv("DOCS_PATH", "./data/champions_league_docs")
    collection_name: str = os.getenv("COLLECTION_NAME", "ucl_clubs")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3")
    use_ollama: bool = os.getenv("USE_OLLAMA", "false").lower() == "true"

settings = Settings()
