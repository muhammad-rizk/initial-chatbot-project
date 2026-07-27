import chromadb
import ollama
from embeddings import embed_query
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

DB_DIR, COLLECTION = "chroma_db", "documents"
CHAT_MODEL = "llama3.2:3b"     
TOP_K = 4
LOG_PATH = Path("eval_logs/interactions.jsonl")
LOG_PATH.parent.mkdir(exist_ok=True)

SYSTEM_PROMPT = (
    "You are a document assistant. Answer the user's question using ONLY the "
    "numbered context provided. After each claim, cite the source number(s) it "
    "came from, like [1] or [2]. If the answer is not in the context, reply "
    "exactly: \"I couldn't find that in the documents.\" Never use outside knowledge."
)

def retrieve(question: str, k: int = TOP_K) -> list[dict]:
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_collection(COLLECTION)
    q_vec = embed_query(question)
    # Executing an approx nearest neighbor search in the vector database (HNSW) graph.
    # using here cosine distance - (default was l2 distance) - to find the closest vectors to the query vector.
    res = collection.query(query_embeddings=[q_vec], n_results=k) 
    # Chroma returns a list-of-lists (one inner list per query); we sent one query.
    hits = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        hits.append({"text": doc, "source": meta["source"],
                     "page": meta["page"], "distance": dist}) # This is now a Cosine Distance: 1 - cosine similarity (0.0 = identical, 1.0 = orthogonal, 2.0 = opposite)
    return hits

def build_context(hits: list[dict]) -> str:
    blocks = []
    for i, h in enumerate(hits, start=1):
        blocks.append(f"[{i}] (from {h['source']}, page {h['page']}):\n{h['text']}")
    return "\n\n".join(blocks)

def answer(question: str):
    hits = retrieve(question)
    user_msg = f"Context:\n{build_context(hits)}\n\nQuestion: {question}"
    resp = ollama.chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
        ],
        options={"temperature": 0},    # grounded + reproducible
    )
    return resp["message"]["content"].strip(), hits

def log_interaction(query, reply, hits, extra=None):
    record = {
        "id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "query": query,
        "answer": reply,
        "retrieved_context": [
            {
                "rank": i + 1,
                "text": h.get("text"),          # the actual chunk content, not just metadata
                "source": h["source"],
                "page": h["page"],
                "distance": h["distance"],
            }
            for i, h in enumerate(hits)
        ],
        "num_chunks_retrieved": len(hits),
        "metadata": extra or {},   # e.g. {"collection": COLLECTION, "embedding_model": "...", "top_k": 5}
    }
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

def main():
    try:
        chromadb.PersistentClient(path=DB_DIR).get_collection(COLLECTION)
    except Exception:
        print("No index found. Run `python ingest.py` first.")
        return

    print("Ask a question about your documents ('exit' to quit).\n")
    while True:
        try:
            q = input("Q: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if q.lower() in {"exit", "quit"}:
            break
        if not q:
            continue

        reply, hits = answer(q)
        print(f"\nA: {reply}\n")
        print("Sources (smaller distance = closer match):")
        for i, h in enumerate(hits, start=1):
            print(f"  [{i}] {h['source']} p.{h['page']}   cosine distance {h['distance']:.3f}")
        print()

        log_interaction(q, reply, hits)

if __name__ == "__main__":
    main()