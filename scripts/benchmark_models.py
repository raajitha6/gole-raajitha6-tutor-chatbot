import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import time
import requests

from backend.app.retrieval import retrieve

OLLAMA_URL = "http://localhost:11434/api/chat"

MODELS = [
    "qwen2:7b",
    "hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF:latest"
]

QUESTIONS = [
    "What is the base of the GOLE number system?",
    "How are GOLE numbers written?",
    "How do you pronounce GOLE numbers?"
]

SYSTEM_PROMPT = """
You are a GOLE Number System tutor.

Answer using only the supplied context.
Do not invent facts.
If the context does not contain the answer, say so.
Keep answers concise.
Cite the source URL supporting your answer.
"""


for question in QUESTIONS:
    print("\n" + "=" * 65)
    print("QUESTION:", question)

    start = time.perf_counter()
    results = retrieve(question, limit=4)
    print("\nRETRIEVED SOURCES:")

    for item in results:
        print(f"\nTitle: {item['title']}")
        print(f"Score: {item['score']:.4f}")
        print(f"URL: {item['url']}")
        print(f"Text: {item['text'][:300]}")
    retrieval_time = time.perf_counter() - start

    context = "\n\n".join(
        f"Source: {item['url']}\n"
        f"Title: {item['title']}\n"
        f"Content: {item['text']}"
        for item in results
    )

    print(f"Retrieval: {retrieval_time:.2f}s")

    for model in MODELS:
        print(f"\nMODEL: {model}")

        start = time.perf_counter()

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion: {question}"
                    }
                ],
                "stream": False,
                "options": {"temperature": 0.1}
            },
            timeout=180
        )

        response.raise_for_status()

        elapsed = time.perf_counter() - start
        data = response.json()

        print(f"Generation time: {elapsed:.2f}s")
        print("Answer:", data["message"]["content"])
