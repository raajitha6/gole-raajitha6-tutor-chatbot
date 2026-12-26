import json
from pathlib import Path

path = Path("data/processed/chunks.json")

with path.open("r", encoding="utf-8") as file:
    chunks = json.load(file)

if isinstance(chunks, dict):
    chunks = chunks.get("chunks", [])

print(f"Total chunks: {len(chunks)}")

for index, chunk in enumerate(chunks, start=1):
    print(f"\n{'=' * 70}")
    print(f"CHUNK {index}")
    print(f"TITLE: {chunk.get('title', 'Unknown')}")
    print(f"URL: {chunk.get('url', 'Unknown')}")
    print(f"CONTENT:\n{chunk.get('text', '')}")
