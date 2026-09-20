  
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

def embedding_implementation (chunks):
    chunk_text = []
    for chunk in chunks:
        chunk_text.append(chunk["text"])
    
    embeddings = model.encode(
        chunk_text,
        normalize_embeddings=True ,
        show_progress_bar=True
    )


    return embeddings


