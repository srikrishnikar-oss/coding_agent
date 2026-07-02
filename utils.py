def clean_code(code_str: str) -> str:
    """Strips markdown code fences and returns clean Python code."""
    code_str = code_str.strip()
    # Handle ```python ... ```
    if "```python" in code_str:
        parts = code_str.split("```python", 1)
        if len(parts) > 1:
            code_str = parts[1].split("```", 1)[0]
    # Handle general ``` ... ```
    elif "```" in code_str:
        parts = code_str.split("```", 1)
        if len(parts) > 1:
            code_str = parts[1].split("```", 1)[0]
    return code_str.strip()
