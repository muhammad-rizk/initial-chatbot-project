import ollama

EMBED_MODEL = "nomic-embed-text" #Asymmetric embedding model for text.

def _embed_one(text: str) -> list[float]:
    resp = ollama.embeddings(model=EMBED_MODEL, prompt=text)
    return resp["embedding"]

def embed_documents(texts: list[str]) -> list[list[float]]:
    """Embed chunks that will be STORED. nomic-embed-text expects the
    'search_document:' prefix on anything being indexed."""
    return [_embed_one(f"search_document: {t}") for t in texts]

def embed_query(text: str) -> list[float]:
    """Embed a user QUESTION. nomic-embed-text expects 'search_query:'."""
    return _embed_one(f"search_query: {text}")