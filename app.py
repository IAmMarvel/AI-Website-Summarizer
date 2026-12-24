import os
import gradio as gr
from arena_app import build_arena_tab
from summarizer import summarize
from agent import agent


# Chat function
def chat(message, history):
    return agent(message)


# Main application
with gr.Blocks() as app:

    # TAB 1: Website Summarizer
    with gr.Tab("🔎 Website Summarizer"):

        gr.Markdown("# AI Website Summarizer")
        gr.Markdown("Enter a website URL to get its AI-generated summary.")

        url = gr.Textbox(
            label="Website URL",
            placeholder="https://example.com"
        )

        summarize_btn = gr.Button("Summarize")

        summary = gr.Markdown(label="Summary")

        summarize_btn.click(
            fn=summarize,
            inputs=url,
            outputs=summary
        )

    # TAB 2: Smart Shop Assistant
    with gr.Tab("🛍️ Smart Shop Assistant"):

        gr.ChatInterface(
            fn=chat,
            title="Smart Shop Assistant",
            description="Ask me about product prices!"
        )

    # TAB 3: LLM Arena
    with gr.Tab("🥊 LLM Arena"):
        build_arena_tab()

if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
    )
