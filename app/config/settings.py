# 🔧 Configurações e variáveis de ambiente
import os
from decouple import config

os.environ["GOOGLE_API_KEY"] = config("GOOGLE_API_KEY")

PERSIST_DIRECTORY = "db"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 400

EMBEDDING_MODEL = "gemini-embedding-001"
