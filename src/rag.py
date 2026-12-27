import os
import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()

DB_DIR = "chroma_db"
COLLECTION_NAME = "pdf_docs"
MODEL_NAME = "gemini-3.5-flash-lite"  # Free-tier model; you can also try "gemini-3.8-flash"

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
chroma_client = chromadb.PersistentClient(path=DB_DIR)
collection = chroma_client.get_collection(name=COLLECTION_NAME)


def retrieve_chunks(question: str, top_k: int = 4) -> list[dict]:
    results = collection.query(query_texts=[question], n_results=top_k)
    docs = results["documents"][0]
    metas = results["metadatas"][0]
    return [
        {"text": doc, "source": meta["source"], "page": meta["page"]}
        for doc, meta in zip(docs, metas)
    ]


def ask_rag(question: str) -> tuple[str, list[dict]]:
    print("-> Searching ChromaDB...")
    chunks = retrieve_chunks(question)
    print(f"-> Found {len(chunks)} chunks. Asking Gemini ({MODEL_NAME})...")

    context = "\n\n".join(
        "Source: " + str(c["source"]) + ", Page " + str(c["page"]) + "\n" + c["text"]
        for c in chunks
    )

    prompt = (
        "You are a helpful assistant. Answer the user's question ONLY using the context provided below.\n"
        'If the answer is not in the context, say "I could not find the answer in the provided PDFs."\n'
        "Always cite the source filename and page number in your answer.\n\n"
        "Context:\n"
        + context
        + "\n\nQuestion: "
        + question
    )
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text, chunks


if __name__ == "__main__":
    print("RAG Chatbot ready! Type 'exit' to quit.\n")
    while True:
        q = input("You: ").strip()
        if not q or q.lower() == "exit":
            break
        answer, sources = ask_rag(q)
        print(f"\nBot: {answer}\n")