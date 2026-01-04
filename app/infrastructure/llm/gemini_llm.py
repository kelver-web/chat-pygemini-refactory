# 🤖 LLM Gemini (infra)

from langchain_google_genai import ChatGoogleGenerativeAI

# Função para criar o LLM
def get_llm(model):
    return ChatGoogleGenerativeAI(model=model)
