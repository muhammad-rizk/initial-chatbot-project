import chromadb
client = chromadb.PersistentClient(
    path="chroma_db"
)


collection = client.get_or_create_collection(
    name="chunks_collection"
)

def store_chunks(chunks, embeddings):

    ids = []

    for i, chunk in enumerate(chunks):
        ids.append(
        f"{chunk['source']}_{chunk['page']}_{i}"
        )

    chunk_text = []

    for chunk in chunks:
        chunk_text.append(chunk["text"])

    metadatas = []

    for chunk in chunks:
        metadatas.append({
            "source": chunk["source"],
            "page": chunk["page"]
        })

    collection.upsert(
        ids=ids,
        documents=chunk_text,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )


def retrieve_chunks( question, model, top_k=3):

    query_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    return results    