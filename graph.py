from langgraph.graph import StateGraph, START, END

from state import AgentState
from router import router
from nodes.planner import planner
from nodes.executor import executor
from nodes.debugger import debugger
from nodes.final import final
builder = StateGraph(AgentState)

builder.add_node("planner", planner)

builder.add_node("execute", executor)

builder.add_node("debug", debugger)

builder.add_node("finish", final)

builder.set_entry_point("planner")

builder.add_edge("planner", "execute")

builder.add_conditional_edges(
    "execute",
    router,
    {
        "debug": "debug",
        "finish": "finish"
    }
)

builder.add_edge("debug", "execute")

builder.set_finish_point("finish")

graph = builder.compile()