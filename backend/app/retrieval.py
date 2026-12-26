import requests
from pathlib import Path
from qdrant_client import QdrantClient

ROOT = Path(__file__).resolve().parents[2]

DB_PATH = ROOT / "data" / "qdrant"
COLLECTION = "gole_knowledge"

OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest"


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

        results = client.query_points(
            collection_name=COLLECTION,
            query=vector,
            limit=limit,
            with_payload=True
        ).points

        return [
            {
                "title": point.payload["title"],
                "url": point.payload["url"],
                "text": point.payload["text"],
                "score": point.score
            }
            for point in results
        ]
    finally:
        client.close()