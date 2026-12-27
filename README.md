# 📄 PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with **Python**, **ChromaDB**, **Google Gemini**, and **Streamlit**. Upload PDFs, index them locally into a vector database, and ask questions grounded in your documents with exact page citations.

![PDF RAG Chatbot Demo](assets/demo.jpeg)

## ✨ Features
- **Local PDF Ingestion**: Extracts text from PDFs using `pypdf`, splits it into overlapping chunks, and stores embeddings locally in ChromaDB (`all-MiniLM-L6-v2`).
- **Grounded Answers**: Uses Google Gemini (`google-genai`) strictly constrained to the retrieved PDF context to minimize hallucinations.
- **Source Citations**: Displays the exact filename, page number, and text chunk used for every answer.
- **Interactive Web UI**: Built with Streamlit for easy PDF uploads and chat history.

## 🛠️ Tech Stack
- **LLM**: Google Gemini (`gemini-3.5-flash-lite` via `google-genai`)
- **Vector Database**: ChromaDB
- **PDF Parsing**: `pypdf`
- **Frontend UI**: Streamlit
- **Environment Management**: `python-dotenv`

## 🚀 How to Run Locally

1. **Clone the repository**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/rag-pdf-chatbot.git
   cd rag-pdf-chatbot