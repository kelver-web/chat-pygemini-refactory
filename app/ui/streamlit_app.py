import streamlit as st

from app.application.chat_controller import ChatController
from app.infrastructure.vector_store.chroma_store import load_vector_store, add_documents
from app.infrastructure.loaders.pdf_loader import process_pdf

st.set_page_config(page_title="Chat PyGemini", page_icon="📄")
st.title("🤖 Chat com seus documentos (RAG)")

controller = ChatController()
vector_store = load_vector_store()

if "messages" not in st.session_state:
    st.session_state.messages = []
    
# o laço for vai mostrar o historico na tela, 
# pois estamos usando o st.session_state,
# onde fica o historico de mensagens no streamlit
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

with st.sidebar:
    st.header('📄 Upload de Arquivos')

    uploaded_files = st.file_uploader(
        "Carregue PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        with st.spinner('Processando documentos...'):
            all_chunks = []
            for file in uploaded_files:
                all_chunks.extend(process_pdf(file))
            vector_store = add_documents(all_chunks, vector_store)

    model = st.selectbox(
        "Modelo Gemini",
        [
            "gemini-3-pro-preview",
            "gemini-3-preview",
            "gemini-2.5-flash",
            "gemini-2.5-flash-lite",
            "gemini-2.5-pro"
        ]
    )

question = st.chat_input("Como posso ajudar você hoje?")

if vector_store and question:
    with st.spinner("Gerando resposta..."):
        response = controller.ask(
            model=model,
            question=question,
            vector_store=vector_store,
            messages=[
                (m["role"], m["content"])
                for m in st.session_state.messages
            ]
        )

    # Renderiza chat
    st.chat_message("human").write(question)
    st.chat_message("ai").write(response)

    # Atualiza histórico
    st.session_state.messages.append({"role": "human", "content": question})
    st.session_state.messages.append({"role": "ai", "content": response})
