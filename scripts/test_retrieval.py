
from backend.app.retrieval import retrieve

question = "What formal alphabet is used in the mathematical foundations of GOLE?"

results = retrieve(question, limit=4)

for i, item in enumerate(results, start=1):
    print("\n" + "=" * 70)
    print(f"RESULT {i}")
    print("Title:", item["title"])
    print("Score:", item["score"])
    print("URL:", item["url"])
    print("\nCONTENT:\n")
    print(item["text"])
