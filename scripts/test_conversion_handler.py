import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.app.conversion_handler import handle_conversion

questions = [
    "Convert 123456 to GOLE",
    "Convert 123456 from GOLE"
]

for question in questions:
    print(f"\nQuestion: {question}")
    print(handle_conversion(question))