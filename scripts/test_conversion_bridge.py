import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.app.conversion import run_conversion

value = "123456"

print("Decimal to GOLE:", run_conversion("toGole", value))
print("GOLE pairs:", run_conversion("golePairs", value))
print("GOLE count:", run_conversion("goleCount", value))
print("GOLE to decimal:", run_conversion("fromGole", value))
