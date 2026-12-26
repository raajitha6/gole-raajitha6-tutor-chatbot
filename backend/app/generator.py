import os
import time
import requests

from backend.app.retrieval import retrieve
from backend.app.conversion_handler import handle_conversion

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = os.getenv("OLLAMA_MODEL", "qwen2:7b")
print
FALLBACK = (
    "I couldn't find enough information in the official GOLE "
    "knowledge sources to answer that confidently."
)

SYSTEM_PROMPT = f"""
You are a GOLE Number System tutor.

STRICT RULES:
1. Answer using ONLY facts explicitly stated in the supplied context.
2. Never use outside knowledge, assumptions, speculation, or inference.
3. If the context does not explicitly answer the question, return
   exactly this sentence and nothing else:
   "{FALLBACK}"
4. Never add explanations, examples, or general knowledge after refusing.
5. Do not guess missing mathematical definitions or symbols.
6. Never perform decimal-to-GOLE or GOLE-to-decimal conversions.
   A deterministic conversion tool handles those separately.
7. Keep answers clear, concise, and directly relevant.
8. Do not cite a source unless it directly supports your answer.

OUTPUT FORMAT:
Answer: <your answer>

SOURCE_IDS: <comma-separated context source numbers>

Use only source numbers supplied in the context.
If refusing, use the exact fallback sentence and:
SOURCE_IDS: NONE
"""


def generate_answer(question):
    total_start = time.perf_counter()

    # 1. Deterministic conversion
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

    # 2. Retrieve knowledge
    retrieval_start = time.perf_counter()
    results = retrieve(question, limit=4)
    retrieval_time = time.perf_counter() - retrieval_start

    print(f"Retrieval time: {retrieval_time:.2f}s", flush=True)

    if not results:
        return {
            "answer": FALLBACK,
            "sources": []
        }

    # 3. Build numbered context
    context_parts = []
    for index, item in enumerate(results, start=1):
        context_parts.append(
            f"[SOURCE {index}]\n"
            f"Title: {item['title']}\n"
            f"URL: {item['url']}\n"
            f"Content: {item['text']}"
        )

    context = "\n\n".join(context_parts)

    # 4. Generate answer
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
            "options": {
                "temperature": 0.1,
                "num_predict":256
                },
                "think":False
        },
        timeout=180
    )

    response.raise_for_status()

    raw_answer = response.json()["message"]["content"].strip()
    generation_time = time.perf_counter() - generation_start

    print(f"LLM generation time: {generation_time:.2f}s", flush=True)

    # 5. Parse answer and selected source IDs
    if "SOURCE_IDS:" not in raw_answer:
        answer = FALLBACK
        selected_sources = []
    else:
        answer_part, source_part = raw_answer.rsplit("SOURCE_IDS:", 1)
        answer = answer_part.replace("Answer:", "", 1).strip()

        if answer.startswith(FALLBACK):
            answer = FALLBACK
            selected_sources = []
        else:
            selected_ids = set()

            for value in source_part.strip().split(","):
                value = value.strip()
                if value.isdigit():
                    selected_ids.add(int(value))

            selected_sources = [
                results[index - 1]
                for index in sorted(selected_ids)
                if 1 <= index <= len(results)
            ]

            if not selected_sources:
                answer = FALLBACK

    # 6. Attach only selected, validated sources
    unique_sources = {}
    for item in selected_sources:
        unique_sources[item["url"]] = item["title"]

    if unique_sources:
        source_lines = "\n".join(
            f"- [{title}]({url})"
            for url, title in unique_sources.items()
        )
        answer += "\n\nSources:\n" + source_lines

    sources = list(unique_sources.keys())

    total_time = time.perf_counter() - total_start

    print(f"Total response time: {total_time:.2f}s", flush=True)
    print("-" * 40, flush=True)

    return {
        "answer": answer,
        "sources": sources
    }
