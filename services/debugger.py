from llm.ollama_client import generate_response
from llm.prompts import debug_code_prompt


def debug_code(code):
    prompt = debug_code_prompt(code)
    return generate_response(prompt)