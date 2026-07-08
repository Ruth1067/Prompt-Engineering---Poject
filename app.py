import gradio as gr
from llm import generate_command

def convert_to_cli(user_input):
    return generate_command(user_input)

demo = gr.Interface(
    fn=convert_to_cli,
    inputs=gr.Textbox(
        label="Natural Language Instruction",
        placeholder="Enter a command in natural language"
    ),
    outputs=gr.Textbox(
        label="CLI Command"
    ),
    title="Natural Language → CLI Command",
    description="Convert human instructions into Windows CLI commands"
)

demo.launch()