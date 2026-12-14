from io import BytesIO
from pathlib import Path
from pypdf import PdfReader
from docx import Document

def load_uploaded_file(uploaded_file):
    name = uploaded_file.name
    suffix = Path(name).suffix.lower()
    raw = uploaded_file.getvalue()
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(raw))
        pages = []
        for i, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append({"text": text, "source": name, "page": i})
        return pages
    if suffix == ".docx":
        doc = Document(BytesIO(raw))
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        return [{"text": text, "source": name, "page": 1}] if text.strip() else []
    if suffix in {".txt", ".md"}:
        text = raw.decode("utf-8", errors="ignore")
        return [{"text": text, "source": name, "page": 1}] if text.strip() else []
    raise ValueError(f"Unsupported file type: {suffix}")

def chunk_pages(pages, chunk_size=900, overlap=150):
    chunks = []
    for page in pages:
        text = page["text"]
        start = 0
        while start < len(text):
            end = min(len(text), start + chunk_size)
            piece = text[start:end].strip()
            if piece:
                chunks.append({
                    "text": piece,
                    "source": page["source"],
                    "page": page["page"]
                })
            if end == len(text):
                break
            start = max(start + 1, end - overlap)
    return chunks
