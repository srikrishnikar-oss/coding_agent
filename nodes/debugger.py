from config import llm
from utils import clean_code

def debugger(state):

    prompt = (
        "Fix this Python code. Return only code.\n"
        "CRITICAL RULES:\n"
        "1. NEVER use interactive console input functions like `input()`. "
        "The code must run 100% autonomously without waiting for user input.\n"
        "2. If the code is meant to be a UI/app, write it as a Streamlit application.\n"
        "3. Otherwise, use hardcoded sample values for test runs.\n\n"
        f"Code:\n{state['code']}\n\n"
        f"Error:\n{state['error'][:1000]}"
    )

    response = llm.invoke(prompt)

    return {

        "code": clean_code(response.content),

        "debug_attempts": state.get("debug_attempts", 0) + 1

    }
