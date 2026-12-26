import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLI_PATH = ROOT / "conversion" / "cli.mjs"

ALLOWED_OPERATIONS = {
    "toGole",
    "fromGole",
    "golePairs",
    "goleCount"
}


def run_conversion(operation: str, value: str):
    if operation not in ALLOWED_OPERATIONS:
        raise ValueError("Unsupported conversion operation.")

    if not isinstance(value, str):
        raise ValueError("Input must be a string.")

    process = subprocess.run(
        ["node", str(CLI_PATH), operation, value],
        capture_output=True,
        text=True,
        timeout=15
    )

    try:
        output = json.loads(process.stdout)
    except json.JSONDecodeError:
        raise RuntimeError("Invalid response from GOLE converter.")

    if not output["success"]:
        raise ValueError(output["error"])

    return output["result"]
