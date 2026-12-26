from backend.app.conversion_handler import handle_conversion
import requests
from backend.app.retrieval import retrieve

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
    conversion_answer = handle_conversion(question)

    if conversion_answer is not None:
        return {
            "answer": conversion_answer,
            "sources": [],
            "type": "conversion"
        }
    results = retrieve(question, limit=4)

    if not results:
        return {
            "answer": "I couldn't find relevant information in the GOLE knowledge base.",
            "sources": []
        }

    context = "\n\n".join(
        f"Source: {item['url']}\n"
        f"Title: {item['title']}\n"
        f"Content: {item['text']}"
        for item in results
    )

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

    return {
        "answer": answer,
        "sources": sources
    }
