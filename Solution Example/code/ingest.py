import chromadb
from chunking import chunk_documents
from embeddings import embed_documents

DATA_DIR, DB_DIR, COLLECTION = "../data", "chroma_db", "documents"

def build_index():
    print("1) Chunking documents...")
    chunks = chunk_documents(DATA_DIR)
    if not chunks:
        print(f"   No PDFs found in ./{DATA_DIR}. Add some and retry.")
        return
    print(f"   {len(chunks)} chunks created.")

    print("2) Embedding chunks (slow on CPU — this is the offline cost)...")
    texts = [c["text"] for c in chunks]
    vectors = embed_documents(texts)

    print("3) Storing in Chroma...")
    client = chromadb.PersistentClient(path=DB_DIR) # persistent client will store the database on disk, so it can be re-used later.
    # Rebuild from scratch so re-running doesn't create duplicates.
    try:
        client.delete_collection(COLLECTION)
    except Exception:
        pass
    collection = client.create_collection(
        name=COLLECTION,
        metadata={"hnsw:space": "cosine"},   # match the cosine similarity we taught
    )
    collection.add(
        ids=[c["chunk_id"] for c in chunks],
        embeddings=vectors,
        documents=texts,
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )
    print(collection.peek())
    print(f"Done. Indexed {len(chunks)} chunks into ./{DB_DIR}.")

if __name__ == "__main__":
    build_index()