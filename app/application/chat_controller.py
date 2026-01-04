# 🎯 Controller (Application Layer)

from app.domain.chains.rag_chain import build_rag_chain
from app.infrastructure.llm.gemini_llm import get_llm


class ChatController:

    def ask(self, model, question, vector_store, messages):
        llm = get_llm(model)

        chain = build_rag_chain(
            llm=llm,
            vector_store=vector_store,
            messages=messages
        )

        result = chain.invoke({"input": question})

        return result["answer"]

