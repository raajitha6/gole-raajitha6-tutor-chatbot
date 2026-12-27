
import json
import re

INPUT_FILE = "data/raw_pages.json"
OUTPUT_FILE = "data/chunks.json"

CHUNK_SIZE = 450
OVERLAP = 80

REMOVE_PHRASES = [
    "Share this tutorial:",
    "Was this tutorial helpful?",
    "Interactive GOLE Handwriting Pad",
    "Write with mouse, stylus, or touch.",
    "Select Number:",
    "Or choose any 00–99:",
]

def clean_text(text):
    for phrase in REMOVE_PHRASES:
        text = text.replace(phrase, "")

    # Remove hashtags and standalone tutorial metadata.
    lines = []
    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            continue

        if line in {"Tutorial", "eSetu Knowledge Base", "3 min read"}:
            continue

        lines.append(line)

    text = "\n".join(lines)

    # Normalize excessive whitespace.
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()


def split_into_chunks(text):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))

        # Prefer ending at a sentence or line boundary.
        if end < len(text):
            boundary = max(
                text.rfind(". ", start, end),
                text.rfind("\n", start, end)
            )

            if boundary > start + CHUNK_SIZE // 2:
                end = boundary + 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - OVERLAP, start + 1)

    return chunks


with open(INPUT_FILE, encoding="utf-8") as file:
    pages = json.load(file)

all_chunks = []

for page in pages:
    cleaned = clean_text(page["content"])
    chunks = split_into_chunks(cleaned)

    for index, chunk in enumerate(chunks):
        all_chunks.append({
            "chunk_id": f"{page['url'].rstrip('/').split('/')[-1]}_{index}",
            "title": page["title"],
            "url": page["url"],
            "text": chunk
        })

    print(
        f"{page['title']}: "
        f"{len(cleaned)} cleaned characters, "
        f"{len(chunks)} chunks"
    )

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, indent=2, ensure_ascii=False)

print(f"\nTotal chunks: {len(all_chunks)}")
print(f"Saved to {OUTPUT_FILE}")
