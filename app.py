# pip install gradio
import os

import gradio as gr
from summarizer import summarize

gr.Interface(
    fn=summarize,                                  # your function
    inputs=gr.Textbox(label="Website URL"),
    outputs=gr.Markdown(label="Summary"),
    title="🔎 AI Website Summarizer",
).launch(
    server_name="0.0.0.0",
    server_port=int(os.getenv("PORT", "7860")),
)