# ingest.py
import argparse
import os
import json

import faiss
import numpy as np
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer


def load_pdf(pdf_path: str):
    """Read PDF and return list of (page_number, cleaned_text)."""
    reader = PdfReader(pdf_path)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        raw = page.extract_text() or ""
        # collapse whitespace and remove line breaks
        cleaned = " ".join(raw.split())
        if cleaned.strip():
            pages.append((i, cleaned))
    return pages


def build_chunks(pages, max_chars: int = 800):
    """Split each page's text into fixed-size chunks."""
    texts = []
    metadatas = []
    for page_num, text in pages:
        for start in range(0, len(text), max_chars):
            chunk = text[start:start + max_chars].strip()
            if not chunk:
                continue
            texts.append(chunk)
            metadatas.append({"page": page_num})
    return texts, metadatas


def build_index(texts, model_name: str = "all-MiniLM-L6-v2"):
    """Embed all texts and build a FAISS cosine-similarity index."""
    print(f"Loading embedding model: {model_name}... - ingest.py:41")
    model = SentenceTransformer(model_name)

    print(f"Embedding {len(texts)} chunks... - ingest.py:44")
    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
    ).astype("float32")

    # Normalize for cosine similarity
    faiss.normalize_L2(embeddings)

    dim = embeddings.shape[1]
    print(f"Embedding dimension: {dim} - ingest.py:56")
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    print("FAISS index built with - ingest.py:59", index.ntotal, "vectors.")
    return index


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=str, required=True, help="Path to the PDF manual")
    parser.add_argument("--index_dir", type=str, required=True, help="Directory to store index files")
    args = parser.parse_args()

    pdf_path = args.pdf
    index_dir = args.index_dir

    os.makedirs(index_dir, exist_ok=True)

    print(f"Loading PDF from: {pdf_path} - ingest.py:74")
    pages = load_pdf(pdf_path)
    print(f"Total nonempty pages: {len(pages)} - ingest.py:76")

    texts, metadatas = build_chunks(pages, max_chars=800)
    print(f"Total text chunks: {len(texts)} - ingest.py:79")

    index = build_index(texts, model_name="all-MiniLM-L6-v2")

    # Save FAISS index
    index_path = os.path.join(index_dir, "faiss.index")
    print(f"Saving FAISS index to: {index_path} - ingest.py:85")
    faiss.write_index(index, index_path)

    # Save metadata + texts
    meta_path = os.path.join(index_dir, "metadatas.json")
    print(f"Saving metadata to: {meta_path} - ingest.py:90")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "texts": texts,
                "metadatas": metadatas,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    print("✅ Ingest completed successfully! - ingest.py:102")


if __name__ == "__main__":
    main()
