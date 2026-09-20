import pymupdf
from pathlib import Path

def load_pdfs(folder_path):
    folder = Path(folder_path)
    pdf_files = list(folder.glob("*.pdf"))
    pages = []
    
    for pdf_path in pdf_files:
        doc = pymupdf.open(pdf_path)

        for page_number, page in enumerate(doc, start=1):

            text = page.get_text()

            if text.strip():
                pages.append({
                    "text": text,
                    "source": pdf_path.name,
                    "page": page_number
                })

        doc.close()

    return pages
