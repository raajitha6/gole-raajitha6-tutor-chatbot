# GOLE Tutor Chatbot

A chatbot that helps users learn the GOLE Number System through RAG-based question answering and deterministic number conversion.

## Features
- Answers GOLE-related questions with source references.
- Converts decimal numbers to GOLE and vice versa.
- Uses the official GOLE conversion package.
- Refuses unsupported questions.

## Tech Stack
Python, FastAPI, Gradio, Ollama, Qdrant, BGE, BM25, Node.js.

## Requirements
- Python 3.11
- Node.js and npm
- Ollama

## Setup

```bash
git clone <your-repository-url>
cd gole-tutor-chatbot

python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
cd conversion
npm install
cd ..
```

Pull the required Ollama models:

```bash
ollama pull qwen2:7b
ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest
```

## Build Knowledge Base

```bash
python ingestion/crawl.py
python ingestion/prepare_data.py
python ingestion/build_index.py
```

## Start the Chatbot

```bash
python -m uvicorn backend.app.main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## Project Structure

```text
gole-tutor-chatbot/
├── backend/              # FastAPI backend and chatbot logic
├── conversion/           # GOLE conversion integration
├── ingestion/            # Data collection and preprocessing
├── scripts/              # Evaluation scripts
├── data/
│   ├── raw/              # Crawled content
│   ├── processed/        # Processed knowledge chunks
│   └── eval/             # Evaluation questions and results
├── docs/
│   └── evaluation.md     # Evaluation methodology and details
├── tests/                # Project tests
├── requirements.txt
├── README.md
└── LICENSE
```

### Evaluation Files

The `data/eval/` directory contains the evaluation dataset and model results:

- `eval_qns.json` – Evaluation questions.
- `eval_results_qwen2_7b.json` – Baseline results.
- `eval_results_qwen3_5_4b_hybrid.json` – Improved configuration results.

See [`docs/evaluation.md`](docs/evaluation.md) for evaluation details.

## Acknowledgement

GOLE Number System™ by eSetu Solutions Pvt. Ltd. – https://esetu.in

## License

Project source code is licensed under the MIT License. The Gole font and the Gole Number System are covered by the [Gole Number System Community Licence (https://www.esetu.in/gole-number-system/licence)](https://www.esetu.in/gole-number-system/licence).