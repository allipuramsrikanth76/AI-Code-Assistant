from llm.ollama_client import generate_response
from llm.prompts import code_completion_prompt


def suggest_code(code):
    prompt = code_completion_prompt(code)
    return generate_response(prompt)


