from typing import Literal
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from backend.app.generator import generate_answer
from backend.app.conversion import run_conversion
import gradio as gr
from fastapi.staticfiles import StaticFiles
from backend.app.ui import demo, CSS

app = FastAPI(
    title="GOLE Tutor Chatbot",
    description="An AI tutor with deterministic GOLE conversion.",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=1)


class ConversionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    direction: Literal["decimal_to_gole", "gole_to_decimal"]
    value: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "cool"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        return generate_answer(request.question)
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer."
        )


@app.post("/convert")
def convert(request: ConversionRequest):
    try:
        if request.direction == "decimal_to_gole":
            result = run_conversion("toGole", request.value)

            return {
                "direction": request.direction,
                "input": request.value,
                "result": result,
                "pairs": run_conversion("golePairs", request.value),
                "gole_count": run_conversion("goleCount", request.value)
            }

        result = run_conversion("fromGole", request.value)

        return {
            "direction": request.direction,
            "input": request.value,
            "result": result
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"
ASSETS_DIR = Path(__file__).resolve().parents[2] / "frontend" / "assets"

# Serve the official font files.
app.mount(
    "/gole-fonts",
    StaticFiles(directory=str(ASSETS_DIR)),
    name="assets"
)

# Mount Gradio as the main interface.
app = gr.mount_gradio_app(
    app,
    demo,
    path="/",
    css=CSS
)