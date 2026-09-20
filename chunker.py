from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
tokenizer = model.tokenizer

def chunk_text(pages, chunk_size=230, overlap=50):
    chunks = [] 

    for page in pages:
        page_text = page["text"]
        tokens = tokenizer.encode(page_text, add_special_tokens=False)

        start = 0
        while start < len(tokens):
            end = start + chunk_size
            chunk_tokens = tokens[start:end]
            # print(len(chunk_tokens))
            chunk_text = tokenizer.decode(chunk_tokens)
            chunks.append({"text": chunk_text,
                           "source": page["source"],
                           "page": page["page"]})
            start = end - overlap

    return chunks
