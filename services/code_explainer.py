from llm.ollama_client import generate_response
from llm.prompts import explain_code_prompt

def explain_code(code):
    prompt = explain_code_prompt(code)
    return generate_response(prompt)