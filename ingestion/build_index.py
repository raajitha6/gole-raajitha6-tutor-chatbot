import json
import requests
from pathlib import Path
from qdrant_client import QdrantClient, models

ROOT = Path(__file__).resolve().parent.parent
CHUNKS_FILE = ROOT / "data" / "processed" / "chunks.json"
DB_PATH = ROOT / "data" / "qdrant"

OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest"
COLLECTION = "gole_knowledge"

with open(CHUNKS_FILE, encoding="utf-8") as file:
    chunks = json.load(file)

def get_embedding(text):
    response = requests.post(
        OLLAMA_URL,
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120
    )
    response.raise_for_status()
    return response.json()["embedding"]

client = QdrantClient(path=str(DB_PATH))

if client.collection_exists(COLLECTION):
    client.delete_collection(COLLECTION)

points = []

for index, chunk in enumerate(chunks):
    vector = get_embedding(chunk["text"])

    if index == 0:
        vector_size = len(vector)
        print("Embedding dimensions:", vector_size)

    points.append(
        models.PointStruct(
            id=index,
            vector=vector,
            payload={
                "chunk_id": chunk["chunk_id"],
                "title": chunk["title"],
                "url": chunk["url"],
                "text": chunk["text"]
            }
        )
    )

    print(f"Embedded {index + 1}/{len(chunks)}")

client.create_collection(
    collection_name=COLLECTION,
    vectors_config=models.VectorParams(
        size=vector_size,
        distance=models.Distance.COSINE
    )
)

client.upsert(collection_name=COLLECTION, points=points)

print("\nIndexing complete!")
print("Stored points:", client.count(COLLECTION).count)

client.close()
