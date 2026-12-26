
import json
import time
import argparse
from pathlib import Path
from collections import defaultdict

from backend.app.generator import generate_answer

ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data" / "eval" / "eval_qns.json"
OUTPUT_FILE = ROOT / "data" / "eval" / "eval_results.json"


def select_stratified(questions, limit):
    """Select questions across categories rather than only from the first category."""

    groups = defaultdict(list)

    for question in questions:
        groups[question["category"]].append(question)

    selected = []

    while len(selected) < limit:
        added = False

        for category in groups:
            if groups[category] and len(selected) < limit:
                selected.append(groups[category].pop(0))
                added = True

        if not added:
            break

    return selected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Number of questions to evaluate (default: 20)"
    )
    args = parser.parse_args()

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        questions = json.load(file)

    selected = select_stratified(questions, args.limit)

    results = []

    print(f"Total questions available: {len(questions)}")
    print(f"Questions selected: {len(selected)}")

    for index, question in enumerate(selected, start=1):

        print("\n" + "=" * 65)
        print(f"[{index}/{len(selected)}] {question['id']}")
        print(f"Category: {question['category']}")
        print(f"Question: {question['question']}")

        start = time.perf_counter()

        try:
            response = generate_answer(question["question"])
            elapsed = time.perf_counter() - start

            record = {
                **question,
                "actual_answer": response.get("answer", ""),
                "actual_sources": response.get("sources", []),
                "actual_type": response.get("type", "answer"),
                "response_time_seconds": round(elapsed, 2),
                "execution_status": "success"
            }

            print(f"Response time: {elapsed:.2f}s")
            print("Answer:", record["actual_answer"])

        except Exception as error:
            elapsed = time.perf_counter() - start

            record = {
                **question,
                "actual_answer": "",
                "actual_sources": [],
                "response_time_seconds": round(elapsed, 2),
                "execution_status": "error",
                "error": str(error)
            }

            print("ERROR:", error)

        results.append(record)

        with OUTPUT_FILE.open("w", encoding="utf-8") as file:
            json.dump(results, file, indent=2, ensure_ascii=False)

    print("\n" + "=" * 65)
    print("EVALUATION RUN COMPLETE")
    print(f"Executed: {len(results)}")
    print(f"Successful: {sum(r['execution_status'] == 'success' for r in results)}")
    print(f"Errors: {sum(r['execution_status'] == 'error' for r in results)}")
    print(f"Results saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
