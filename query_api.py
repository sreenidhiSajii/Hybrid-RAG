# query_api.py
import argparse
import json

import faiss
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from sentence_transformers import SentenceTransformer


# -----------------------------
# Load embedding model
# -----------------------------
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
model = SentenceTransformer(EMBEDDING_MODEL_NAME)


class QueryRequest(BaseModel):
    question: str
    top_k: int = 5


app = FastAPI()


def load_index_and_metadata(index_dir: str):
    """Load FAISS index and metadata (texts + metadatas)."""
    index = faiss.read_index(f"{index_dir}/faiss.index")
    with open(f"{index_dir}/metadatas.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    texts = data["texts"]
    metadatas = data["metadatas"]
    return index, texts, metadatas


@app.post("/query")
def query(req: QueryRequest):
    question = req.question
    top_k = req.top_k

    # Encode question
    q_emb = model.encode([question], convert_to_numpy=True).astype("float32")
    faiss.normalize_L2(q_emb)

    # Search FAISS
    D, I = app.state.index.search(q_emb, top_k)

    contexts = []
    best_score = -1.0
    best_text = None
    best_meta = None

    for score, idx in zip(D[0], I[0]):
        if idx < 0:
            continue

        text = app.state.texts[idx]
        meta = app.state.metadatas[idx]

        ctx = {
            "metadata": meta,
            "score": float(score),
            "text": text,
        }
        contexts.append(ctx)

        if score > best_score:
            best_score = score
            best_text = text
            best_meta = meta

    # I DON'T KNOW condition
    if len(contexts) == 0 or best_score < 0.30:
        return {
            "answer": "I don't know",
            "contexts": contexts,
            "num_chunks_returned": len(contexts),
        }

    # Otherwise, answer from the best chunk
    page = best_meta.get("page") if isinstance(best_meta, dict) else None
    if page is not None:
        answer = f"Based on the manual (page {page}): {best_text}"
    else:
        answer = f"Based on the manual: {best_text}"

    return {
        "answer": answer,
        "contexts": contexts,
        "num_chunks_returned": len(contexts),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--index_dir", type=str, required=True)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    # Load index + metadata into app.state
    app.state.index, app.state.texts, app.state.metadatas = load_index_and_metadata(
        args.index_dir
    )

    uvicorn.run(app, host="0.0.0.0", port=args.port)
