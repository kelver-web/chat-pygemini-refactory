# 🧩 Prompt (domínio)

from langchain_core.prompts import ChatPromptTemplate

# Função para criar o prompt de RAG, que combina o contexto e a pergunta do usuário
def get_rag_prompt(messages):
    system_prompt = """
        Use o contexto fornecido para responder à pergunta.
        Se não encontrar a resposta, diga que não há informação disponível.
        Responda em Markdown, de forma clara e didática.

        Contexto: {context}
    """
    
    prompt_messages = [('system', system_prompt)] # Mensagens do prompt, To dizendo com o sistema deve se comportar.
    
    for role, content in messages:
        if role and content:
            prompt_messages.append((role, content)) # Adiciona a pergunta do usuário
            
    # Pergunta atual
    prompt_messages.append(("human", "{input}"))
    
    return ChatPromptTemplate.from_messages(prompt_messages)

# 👉 Prompt virou objeto de domínio.
