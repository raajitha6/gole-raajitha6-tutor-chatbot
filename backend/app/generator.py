
import time
import requests

from backend.app.retrieval import retrieve
from backend.app.conversion_handler import handle_conversion

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2:7b"

SYSTEM_PROMPT = """
You are a helpful GOLE Number System tutor.

Rules:
1. Answer using ONLY the supplied knowledge context.
2. Do not invent facts or fill gaps with assumptions.
3. Cite factual claims using the supplied source URLs.
4. If the context does not contain the answer, say:
   "I couldn't find enough information in the official GOLE
   knowledge sources to answer that confidently."
5. Never perform decimal-to-GOLE or GOLE-to-decimal conversions.
   A deterministic conversion tool will handle those separately.
6. Explain concepts clearly and simply.
7. Distinguish official source claims from general explanations.
"""


def generate_answer(question):
    total_start = time.perf_counter()

    # 1. Check deterministic conversion first
    conversion_start = time.perf_counter()
    conversion_answer = handle_conversion(question)
    conversion_time = time.perf_counter() - conversion_start

    if conversion_answer is not None:
        total_time = time.perf_counter() - total_start

        print(f"Conversion time: {conversion_time:.2f}s", flush=True)
        print(f"Total response time: {total_time:.2f}s", flush=True)

        return {
            "answer": conversion_answer,
            "sources": [],
            "type": "conversion"
        }

    # 2. Retrieve relevant knowledge
    retrieval_start = time.perf_counter()

    results = retrieve(question, limit=4)

    retrieval_time = time.perf_counter() - retrieval_start

    print(f"Retrieval time: {retrieval_time:.2f}s", flush=True)

    if not results:
        total_time = time.perf_counter() - total_start
        print(f"Total response time: {total_time:.2f}s", flush=True)

        return {
            "answer": "I couldn't find relevant information in the GOLE knowledge base.",
            "sources": []
        }

    # 3. Prepare context
    context = "\n\n".join(
        f"Source: {item['url']}\n"
        f"Title: {item['title']}\n"
        f"Content: {item['text']}"
        for item in results
    )

    # 4. Generate answer using Ollama
    generation_start = time.perf_counter()

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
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

    answer = response.json()["message"]["content"].strip()

    generation_time = time.perf_counter() - generation_start

    print(f"LLM generation time: {generation_time:.2f}s", flush=True)

    # 5. Attach unique sources
    unique_sources = {
        item["url"]: item["title"]
        for item in results
    }

    source_lines = "\n".join(
        f"- [{title}]({url})"
        for url, title in unique_sources.items()
    )

    answer += "\n\nSources:\n" + source_lines

    sources = list(dict.fromkeys(item["url"] for item in results))

    total_time = time.perf_counter() - total_start

    print(f"Total response time: {total_time:.2f}s", flush=True)
    print("-" * 40, flush=True)

    return {
        "answer": answer,
        "sources": sources
    }