# 🔌 Embeddings (infraestrutura)

from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings

from app.config.settings import EMBEDDING_MODEL


def get_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL
    )
