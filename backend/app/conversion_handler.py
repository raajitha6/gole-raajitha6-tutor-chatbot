import re
from backend.app.conversion import run_conversion


def handle_conversion(question: str):
    question = question.strip()

    # Decimal → GOLE
    decimal_match = re.search(
        r"\bconvert\s+(\d+)\s+to\s+gole\b",
        question,
        re.IGNORECASE
    )

    if decimal_match:
        value = decimal_match.group(1)

        result = run_conversion("toGole", value)
        pairs = run_conversion("golePairs", value)
        count = run_conversion("goleCount", value)

        return (
            f"GOLE representation: {result}\n"
            f"GOLE pairs: {' | '.join(pairs)}\n"
            f"Number of GOLE digits: {count}"
        )

    # GOLE → Decimal
    gole_match = re.search(
        r"\bconvert\s+(\d+)\s+from\s+gole\b",
        question,
        re.IGNORECASE
    )

    if gole_match:
        value = gole_match.group(1)
        result = run_conversion("fromGole", value)

        return f"Decimal representation: {result}"

    return None
