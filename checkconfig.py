from pathlib import Path
from src.config import get_settings


ROOT = Path(__file__).resolve().parent
DOCUMENTS_DIR = ROOT / "documents"



s = get_settings()

if not s.openai_api_key:
    raise RuntimeError("OPENAI_API_KEY is missing. Add it to your .env file.")
if not s.pinecone_api_key:
    raise RuntimeError("PINECONE_API_KEY is missing. Add it to your .env file.")

print("=" * 68)
print("CloudOps Sentinel - Pinecone Knowledge Base Ingestion")
print("=" * 68)
print(f"OpenAI embedding model : {s.embedding_model}")
print(f"Embedding dimension    : {s.embedding_dimension}")
print(f"Pinecone index         : {s.pinecone_index_name}")
print(f"Pinecone namespace     : {s.pinecone_namespace}")
print(f"Documents directory    : {DOCUMENTS_DIR}")

