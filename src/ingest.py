import os
import chromadb
from pypdf import PdfReader

DATA_DIR = "data"
DB_DIR = "chroma_db"
COLLECTION_NAME = "pdf_docs"


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 150) -> list[str]:
    """Split text into overlapping chunks so context isn't cut awkwardly."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def ingest_pdfs():
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    pdf_files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith(".pdf")]
    if not pdf_files:
        print(f"No PDF files found in '{DATA_DIR}/'. Add a PDF and try again.")
        return

    all_docs, all_ids, all_metadatas = [], [], []

    for filename in pdf_files:
        path = os.path.join(DATA_DIR, filename)
        reader = PdfReader(path)
        print(f"Reading {filename} ({len(reader.pages)} pages)...")

        for page_num, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if not text:
                continue

            for idx, chunk in enumerate(chunk_text(text)):
                all_docs.append(chunk)
                all_ids.append(f"{filename}_p{page_num}_c{idx}")
                all_metadatas.append({"source": filename, "page": page_num})

    if all_docs:
        collection.upsert(documents=all_docs, ids=all_ids, metadatas=all_metadatas)
        print(f"Done! Stored {len(all_docs)} chunks in '{DB_DIR}/'.")
    else:
        print("No extractable text found in the PDFs.")


if __name__ == "__main__":
    ingest_pdfs()