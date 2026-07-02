from typing import TypedDict

class AgentState(TypedDict):

    prompt: str

    code: str

    output: str

    error: str

    debug_attempts: int

    final_answer: str
