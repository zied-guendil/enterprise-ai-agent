import os

from dotenv import load_dotenv

load_dotenv()

# =====================================
# LLM Configuration
# =====================================

GROQ_MODEL = os.getenv("GROQ_MODEL")

# =====================================
# Embedding Configuration
# =====================================

EMBEDDING_MODEL = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)

EMBEDDING_DIMENSION = 384

# =====================================
# Retrieval Configuration
# =====================================

TOP_K = 5
SIMILARITY_THRESHOLD = 0.3

# =====================================
# Vector Database Configuration
# =====================================

CHROMA_DB_PATH = "data/chroma_db"
COLLECTION_NAME = "company_documents"

# =====================================
# Documents Configuration
# =====================================

DOCUMENTS_PATH = "data/documents"