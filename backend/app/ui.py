
import re
import gradio as gr

from backend.app.generator import generate_answer
from backend.app.conversion import run_conversion


def respond(message, history):
    if not message or not message.strip():
        return "", history

    history = history or []

    try:
        result = generate_answer(message.strip())
        answer = result["answer"]

    except Exception:
        answer = "Sorry, I couldn't process that request. Please try again."

    history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer}
    ]

    return "", history


def convert_number(direction, value):
    value = (value or "").strip()

    if not re.fullmatch(r"\d+", value):
        return "Please enter digits only.", ""

    try:
        if direction == "Decimal → GOLE":
            result = run_conversion("toGole", value)
            pairs = run_conversion("golePairs", value)
            count = run_conversion("goleCount", value)

            details = (
                f"**GOLE pairs:** {' | '.join(pairs)}\n\n"
                f"**Number of GOLE digits:** {count}"
            )

            glyph_html = f"""
                <div class="gole-result">
                    <div class="gole-label">GOLE representation</div>
                    <div class="gole-number">{result}</div>
                </div>
            """

            return details, glyph_html

        result = run_conversion("fromGole", value)

        details = f"**Decimal representation:** {result}"

        glyph_html = f"""
            <div class="gole-result">
                <div class="gole-label">GOLE input</div>
                <div class="gole-number">{value}</div>
            </div>
        """

        return details, glyph_html

    except (ValueError, RuntimeError) as error:
        return f"**Conversion error:** {error}", ""


CSS = """
@font-face {
    font-family: 'GoleStandard';
    src: url('/gole-fonts/GoleStandard.woff2') format('woff2'),
         url('/gole-fonts/GoleStandard.woff') format('woff'),
         url('/gole-fonts/GoleStandard.ttf') format('truetype');
    font-display: block;
}

.gole-result {
    padding: 24px;
    margin-top: 12px;
    border-radius: 14px;
    background: var(--block-background-fill);
    text-align: center;
}

.gole-label {
    font-size: 14px;
    color: var(--body-text-color-subdued);
    margin-bottom: 16px;
}

.gole-number {
    font-family: 'GoleStandard', serif;
    font-variant-ligatures: common-ligatures;
    font-feature-settings: "liga" 1;
    letter-spacing: normal;
    font-size: 76px;
    line-height: 1.5;
    overflow-wrap: anywhere;
}

.gradio-container {
    max-width: 1100px !important;
    margin: auto !important;
}

footer {
    display: none !important;
}

.gole-result {
    padding: 16px;
}
"""


def create_demo():
    with gr.Blocks(title="GOLE Tutor") as demo:

        gr.Markdown(
            """
            # GOLE Tutor

            ### Learn, explore and convert numbers in the GOLE Number System.
            """
        )

        with gr.Tabs():

            with gr.Tab("AI Tutor"):
                chatbot = gr.Chatbot(
                    label="Conversation",
                    height=300,
                    autoscroll=True
                )

                with gr.Row():
                    message = gr.Textbox(
                        placeholder="Ask something about GOLE...",
                        show_label=False,
                        scale=7
                    )

                    send = gr.Button("Send", variant="primary", scale=1)

                send.click(
                    respond,
                    inputs=[message, chatbot],
                    outputs=[message, chatbot]
                )

                message.submit(
                    respond,
                    inputs=[message, chatbot],
                    outputs=[message, chatbot]
                )

            with gr.Tab("GOLE Converter"):
                gr.Markdown("### Convert between Decimal and GOLE")

                direction = gr.Radio(
                    choices=["Decimal → GOLE", "GOLE → Decimal"],
                    value="Decimal → GOLE",
                    label="Conversion direction"
                )

                number = gr.Textbox(
                    label="Enter number",
                    placeholder="e.g. 123456"
                )

                convert_button = gr.Button(
                    "Convert",
                    variant="primary"
                )

                details = gr.Markdown(label="Conversion details")
                glyph_display = gr.HTML(label="GOLE glyph display")

                convert_button.click(
                    convert_number,
                    inputs=[direction, number],
                    outputs=[details, glyph_display]
                )

        gr.Markdown(
            """
            ---
            Gole Number System™ by eSetu Solutions Pvt. Ltd. –
            https://esetu.in
            """
        )

    return demo


demo = create_demo()