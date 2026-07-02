def router(state):
    if state["error"] and state.get("debug_attempts", 0) < 2:
        return "debug"
    return "finish"
