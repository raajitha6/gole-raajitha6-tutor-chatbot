import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.app.generator import generate_answer

question = "What is the base of the GOLE number system?"

result = generate_answer(question)

print("\nQUESTION:", question)
print("\nANSWER:\n", result["answer"])

print("\nRETRIEVED SOURCES:")
for source in result["sources"]:
    print(source)
