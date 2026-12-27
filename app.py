import os
import streamlit as st
from src.ingest import ingest_pdfs, DATA_DIR
from src.rag import ask_rag

st.set_page_config(page_title="PDF RAG Chatbot", page_icon="📄", layout="centered")
st.title("📄 PDF RAG Chatbot")
st.caption("Ask questions grounded in your uploaded PDFs (powered by ChromaDB + Gemini).")

# Sidebar: PDF Upload & Indexing
with st.sidebar:
    st.header("Upload PDFs")
    uploaded_files = st.file_uploader(
        "Drop PDF files here", type=["pdf"], accept_multiple_files=True
    )
    if uploaded_files and st.button("Process & Index PDFs"):
        os.makedirs(DATA_DIR, exist_ok=True)
        for file in uploaded_files:
            with open(os.path.join(DATA_DIR, file.name), "wb") as f:
                f.write(file.getbuffer())
        with st.spinner("Chunking and storing in ChromaDB..."):
            ingest_pdfs()
        st.success(f"Indexed {len(uploaded_files)} file(s)! You can ask questions now.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("View retrieved sources"):
                for s in msg["sources"]:
                    st.markdown(f"**{s['source']} — Page {s['page']}**")
                    st.caption(s["text"])

# Chat input
if question := st.chat_input("Ask a question about your PDFs..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching PDFs & thinking..."):
            answer, sources = ask_rag(question)
        st.markdown(answer)
        with st.expander("View retrieved sources"):
            for s in sources:
                st.markdown(f"**{s['source']} — Page {s['page']}**")
                st.caption(s["text"])

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )