import subprocess

def executor(state):

    # Write to temp.py in the root workspace folder
    with open("temp.py", "w", encoding="utf-8") as f:
        f.write(state["code"])

    # Write to generated/temp.py for backup/compatibility
    with open("generated/temp.py", "w", encoding="utf-8") as f:
        f.write(state["code"])

    # If the code imports streamlit, compile it to check for syntax errors
    # rather than running it (which fails due to missing run context)
    if "import streamlit" in state["code"] or "from streamlit" in state["code"]:
        result = subprocess.run(
            ["python", "-m", "py_compile", "temp.py"],
            capture_output=True,
            text=True,
            encoding="utf-8"
        )
        if result.returncode == 0:
            return {
                "output": "Streamlit app compiled successfully. Run 'streamlit run temp.py' to view it.",
                "error": ""
            }
        else:
            return {
                "output": "",
                "error": result.stderr
            }

    try:
        result = subprocess.run(
            ["python", "temp.py"],
            capture_output=True,
            text=True,
            timeout=5,
            encoding="utf-8"
        )
        return {
            "output": result.stdout,
            "error": result.stderr
        }
    except subprocess.TimeoutExpired:
        return {
            "output": "",
            "error": (
                "Execution timed out. The script took too long to run and may be waiting for "
                "interactive console input (like input()). Please write code that runs autonomously "
                "with hardcoded test inputs, or use Streamlit for interactive apps."
            )
        }