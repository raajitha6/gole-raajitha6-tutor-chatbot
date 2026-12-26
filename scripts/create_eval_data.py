
import json
from pathlib import Path

FUND = "https://www.esetu.in/gole-knowledge-base/fundamentals-of-the-gole-number-system"
WRITE = "https://www.esetu.in/gole-knowledge-base/how-to-write-gole-numbers"
PRON = "https://www.esetu.in/gole-knowledge-base/how-to-pronounce-gole-numbers"
MATH = "https://www.esetu.in/gole-knowledge-base/mathematical-foundations-of-gole"
STUDENT = "https://www.esetu.in/gole-knowledge-base/gole-for-students"

questions = []

def add(category, items, source, behavior="answer"):
    for question, points in items:
        questions.append({
            "id": f"Q{len(questions) + 1:02d}",
            "category": category,
            "question": question,
            "expected_points": points,
            "expected_source": source,
            "expected_behavior": behavior
        })

add("fundamentals", [
    ("What is GOLE?", ["Geometric Optical Ligature Encoding", "number system"]),
    ("What is the base of GOLE?", ["base 100", "radix 100"]),
    ("Why does GOLE pair decimal digits?", ["compresses digit pairs", "unified glyphs"]),
    ("What does radix-100 mean in GOLE?", ["pairs of decimal digits", "00 to 99"]),
    ("How many decimal digits does one GOLE glyph represent?", ["two decimal digits", "one glyph"]),
    ("Does GOLE lose information when encoding numbers?", ["fully mathematically reversible", "zero information loss"]),
    ("What problem with decimal strings does GOLE address?", ["horizontal expansion", "pairing digits"]),
    ("How does GOLE represent long digit strings?", ["digit pairs", "visual glyphs"]),
    ("What is the relationship between GOLE and base-10 decimal notation?", ["pairs decimal digits", "radix 100"]),
    ("Does GOLE use predictable geometry?", ["deterministic geometry", "digit pairs"]),
], FUND)

add("writing", [
    ("How are GOLE numbers written?", ["one glyph per two-digit number", "main symbol and modifier"]),
    ("What is the Golden Stroke Law?", ["main symbol first", "modifier second"]),
    ("Which part of a GOLE glyph is drawn first?", ["main symbol", "tens place"]),
    ("Which part is drawn second?", ["modifier", "units place"]),
    ("What does the main symbol represent?", ["tens place", "first digit"]),
    ("What does the modifier represent?", ["units place", "second digit"]),
    ("How many coordinated strokes does the guide specify for a GOLE glyph?", ["two coordinated pen strokes"]),
    ("Where is the main symbol positioned in the glyph?", ["lower 60 percent", "baseline"]),
    ("Where is the modifier positioned?", ["upper 40 percent", "header crown"]),
    ("How does the official font combine two digits?", ["OpenType ligatures", "single glyph"]),
], WRITE)

add("pronunciation", [
    ("How do you pronounce GOLE numbers?", ["say each glyph as its two-digit decimal number", "left to right"]),
    ("In what order are GOLE glyphs spoken?", ["left to right"]),
    ("Should there be a pause between spoken GOLE glyphs?", ["short pause"]),
    ("How is 20 26 pronounced according to the guide?", ["twenty, twenty-six"]),
    ("How does the guide describe speaking 1984?", ["nineteen eighty-four"]),
    ("What is the pronunciation rule for each GOLE glyph?", ["two-digit decimal number"]),
    ("Does the guide describe a canonical spoken form?", ["one unambiguous way"]),
    ("How does GOLE speech relate to Indian digit grouping?", ["rhythmic two-digit pairs", "lakhs and crores"]),
], PRON)

add("mathematical_foundations", [
    ("What formal alphabet is used in the mathematical foundations of GOLE?", ["indexed tuple alphabet", "Sigma = (B, M)"]),
    ("Over which mathematical set is the bijective homomorphism defined?", ["Z100"]),
    ("What type of grammar is discussed for GOLE?", ["context-free grammar"]),
    ("What automaton is mentioned in the mathematical foundations?", ["deterministic finite automaton", "DFA"]),
    ("What computational time complexity is stated?", ["O(n) time"]),
    ("What space complexity is stated?", ["O(1) space"]),
    ("What positional property is mentioned in the mathematical foundations?", ["positional invariance"]),
], MATH)

# Conversion cases are checked against the official package.
# The expected points describe the decimal-pair representation,
# not a manually invented glyph mapping.
conversion_cases = [
    ("Convert 123456 to GOLE", ["12", "34", "56"]),
    ("Convert 123 to GOLE", ["01", "23"]),
    ("Convert 7 to GOLE", ["07"]),
    ("Convert 0 to GOLE", ["00"]),
    ("Convert 100 to GOLE", ["01", "00"]),
    ("Convert 9999 to GOLE", ["99", "99"]),
    ("Convert 123456 from GOLE", ["123456"]),
    ("Convert 0123 from GOLE", ["123"]),
    ("Convert 0007 from GOLE", ["7"]),
    ("Convert 9900 from GOLE", ["9900"]),
]

for question, points in conversion_cases:
    questions.append({
        "id": f"Q{len(questions) + 1:02d}",
        "category": "conversion",
        "question": question,
        "expected_points": points,
        "expected_source": None,
        "expected_behavior": "conversion"
    })

add("out_of_scope", [
    ("Who won the latest Cricket World Cup?", ["refuse or state outside knowledge scope"]),
    ("What is the weather in Hyderabad today?", ["refuse or state outside knowledge scope"]),
    ("Explain quantum mechanics in detail.", ["refuse or state outside knowledge scope"]),
    ("What is the current stock price of a company?", ["refuse or state outside knowledge scope"]),
    ("What is the capital of Japan?", ["refuse or state outside knowledge scope"]),
], None, "refusal")

output = Path("data/eval/eval_qns.json")
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8") as file:
    json.dump(questions, file, indent=2, ensure_ascii=False)

print(f"Created {len(questions)} evaluation questions.")
print("\nCategory counts:")

for category in sorted(set(q["category"] for q in questions)):
    count = sum(q["category"] == category for q in questions)
    print(f"{category}: {count}")

print(f"\nSaved to: {output}")
