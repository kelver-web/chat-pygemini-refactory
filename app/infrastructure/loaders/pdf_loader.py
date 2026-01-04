# 📄 Loader de PDF (infraestrutura)

import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from app.config.settings import CHUNK_SIZE, CHUNK_OVERLAP


def process_pdf(file):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(file.read())
        temp_file_path = tmp_file.name
        
    loader = PyPDFLoader(temp_file_path)
    docs = loader.load() # Carrega o documento PDF, retornando uma lista de Documentos do LangChain
    
    os.remove(temp_file_path) # Remove o arquivo temporário do disco para não armazenar arquivos desnecessários, lixo.
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    
    return splitter.split_documents(documents=docs)

# 👉 Streamlit não sabe como PDF é processado.
