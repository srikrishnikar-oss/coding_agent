from config import llm
from utils import clean_code

def planner(state):

    prompt = (
        "Return only concise Python code for this task.\n"
        "CRITICAL RULES:\n"
        "1. NEVER use interactive console input functions like `input()`. "
        "The code must run 100% autonomously without waiting for user input.\n"
        "2. If the user asks for a 'UI', 'website', 'app', 'interactive calculator', or 'calculator app', "
        "you MUST generate a Streamlit application (import streamlit as st) and build the interactive elements using Streamlit.\n"
        "3. If they ask for a simple script or logic, implement hardcoded test inputs and print the results.\n\n"
        f"Task:\n{state['prompt']}"
    )

    response = llm.invoke(prompt)

    return {

        "code": clean_code(response.content)

    }
