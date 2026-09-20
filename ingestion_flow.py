
from PDF_Preprocessing import load_pdfs
from chunker import chunk_text
from embeddings import embedding_implementation
from vector_DB import store_chunks

print("\n#################################################\n\nStarting the ingestion flow...\n\n\n")
pages = load_pdfs("data/samples")
print(f"Loaded {len(pages)} pages\n")

chunks = chunk_text(pages, chunk_size=230, overlap=50)
print(f"Created {len(chunks)} chunks\n")

embeddings = embedding_implementation(chunks)
print(f"Created embeddings with shape: {embeddings.shape}\n")

store_chunks(
    chunks,
    embeddings
)
print("Chunks stored in Chroma")