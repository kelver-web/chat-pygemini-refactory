# 🔗 Chain RAG (domínio)

from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.retrieval import create_retrieval_chain
from app.domain.prompts.rag_prompt import get_rag_prompt

# Função para criar o chain de RAG, que combina o contexto e a pergunta do usário
def build_rag_chain(llm, vector_store, messages):
    retriever = vector_store.as_retriever()
    prompt = get_rag_prompt(messages)
    
    # Cria o chain, a função create_stuff_documents_chain cria um chain que combina os chunks com a pergunta do usário
    combine_chain = create_stuff_documents_chain(
        llm=llm,
        prompt=prompt,
    )
    
    return create_retrieval_chain(retriever, combine_chain)
