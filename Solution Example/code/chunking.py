import os
from pypdf import PdfReader

def load_pdf_pages(path: str) -> list[tuple[int, str]]:
    """Return [(page_number, text), ...] for one PDF. Page numbers start at 1."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    reader = PdfReader(path)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        pages.append((i, page.extract_text() or ""))
    return pages

def chunk_text(text: str, chunk_size: int = 200, overlap: int = 40) -> list[str]:
    """Split text into overlapping windows measured in WORDS. (Manual chunking)"""
    words = text.split()
    if not words:
        return []
    chunks, start = [], 0
    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = end - overlap        # step back to create the overlap
    return chunks

def chunk_documents(data_dir: str) -> list[dict]:
    """Walk a folder of PDFs -> list of chunk dicts with text + metadata."""
    all_chunks = []
    for filename in sorted(os.listdir(data_dir)):
        # Only chunks PDFs
        if not filename.lower().endswith(".pdf"):
            continue
        path = os.path.join(data_dir, filename)
        for page_num, page_text in load_pdf_pages(path):
            for j, chunk in enumerate(chunk_text(page_text)):
                all_chunks.append({
                    "text": chunk,
                    "source": filename,
                    "page": page_num,
                    "chunk_id": f"{filename}_p{page_num}_c{j}",
                })
    return all_chunks

if __name__ == "__main__":
    pages = load_pdf_pages("..\\data\\Attention is all you need.pdf")
    for page_num, text in pages:
        chunks = chunk_text(text)
        for i, chunk in enumerate(chunks[:3]):  # Print first 3 chunks
            print(f"Page {page_num}, Chunk {i + 1}: {chunk[:20]}")