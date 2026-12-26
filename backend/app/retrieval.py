import requests
from pathlib import Path
from qdrant_client import QdrantClient
from rank_bm25 import BM25Okapi
import json

ROOT = Path(__file__).resolve().parents[2]

DB_PATH = ROOT / "data" / "qdrant"
COLLECTION = "gole_knowledge"
CHUNKS_PATH = ROOT / "data" / "processed" / "chunks.json"

OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest"

with open(CHUNKS_PATH, encoding="utf-8") as f:
    CHUNKS = json.load(f)
    
def tokenize(text):
    return text.lower().replace("$", " ").split()

BM25 = BM25Okapi([tokenize(c["text"]) for c in CHUNKS])

def get_embedding(text):
    response = requests.post(
        OLLAMA_URL,
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120
    )
    response.raise_for_status()
    return response.json()["embedding"]


def retrieve(query, limit=4):
    client = QdrantClient(path=str(DB_PATH))

    try:
        vector = get_embedding(query)
        dense_results = client.query_points(
            collection_name=COLLECTION,
            query=vector,
            limit=limit,
            with_payload=True
        ).points
        dense_ids = [int(p.id) for p in dense_results]

        bm25_scores = BM25.get_scores(tokenize(query))
        keyword_ids = sorted(
            range(len(bm25_scores)),
            key=lambda i: bm25_scores[i],
            reverse=True
        )[:10]

        # Reciprocal Rank Fusion
        scores = {}

        for rank, idx in enumerate(dense_ids, start=1):
            scores[idx] = scores.get(idx, 0) + 1 / (60 + rank)

        for rank, idx in enumerate(keyword_ids, start=1):
            scores[idx] = scores.get(idx, 0) + 1 / (60 + rank)

        ranked_ids = sorted(scores, key=scores.get, reverse=True)[:limit]
        
        return [
            {
                "title": CHUNKS[idx]["title"],
                "url": CHUNKS[idx]["url"],
                "text": CHUNKS[idx]["text"],
                "score": scores[idx]
            }
            for idx in ranked_ids
        ]
    finally:
        client.close()