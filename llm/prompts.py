def code_completion_prompt(code):
    return f"""
You are an expert software engineer.
Complete the following code:

{code}

Return only code. No explanation.
"""

def explain_code_prompt(code):
    return f"""
Explain the following code clearly:

{code}
"""

def debug_code_prompt(code):
    return f"""
Find bugs and fix the code:

{code}

Return:
1. Issue
2. Fix
3. Corrected code
"""