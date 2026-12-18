
from src.config import (
    OPENAI_API_KEY,
    LLM_MODEL,
    JUDGE_MODEL,
    EMBEDDING_MODEL
#     CHROMA_DB_PATH,
#     DOCUMENTS_PATH
  )

print("Configuration loaded successfully!")
print("API Key loaded:", bool(OPENAI_API_KEY))
print("LLM Model:", LLM_MODEL)
print("Judge Model:", JUDGE_MODEL)
print("Embedding Model:", EMBEDDING_MODEL)
# print("ChromaDB Path:", CHROMA_DB_PATH)
# print("Documents Path:", DOCUMENTS_PATH)
