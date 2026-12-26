import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.app.retrieval import retrieve

questions = [
    "What is the base of the GOLE number system?",
    "How should GOLE numbers be pronounced?",
    "What is the order of strokes when writing a GOLE glyph?",
    "What are the mathematical foundations of GOLE?"
]

for question in questions:
    print("\nQUESTION:", question)

    results = retrieve(question, limit=3)

    for result in results:
        print(f"\nTitle: {result['title']}")
        print(f"Score: {result['score']:.4f}")
        print(f"Source: {result['url']}")
        print(f"Text: {result['text'][:250]}")
