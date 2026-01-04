# 🧠 Vector Store (infraestrutura)
import os
from langchain_chroma import Chroma
from app.config.settings import PERSIST_DIRECTORY
from app.infrastructure.embeddings.gemini_embeddings import get_embeddings


# Função para carregar o vetor store existente, se houver, para evitar recriar toda vez, evitando o carregamento desnecessário
def load_vector_store():
    # Verifica se o diretorio existe, 
    if os.path.exists(PERSIST_DIRECTORY):
        return Chroma(
            persist_directory=PERSIST_DIRECTORY,
            embedding_function=get_embeddings()
        )
    # Se não existir, retorna None
    return None

# Função para adicionar documentos ao vector store, ou criar um novo se não houver
def add_documents(chunks, vector_store=None):
    # Se o vector store existir, adiciona os chunks ao vector store
    if vector_store:
        vector_store.add_documents(chunks)
        return vector_store

    # Se o vector store nao existir, cria um novo
    return Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )
