"""Small LangGraph tool: split a task into steps, validate them, summarise.

Deterministic (no LLM) so it is free and testable.
"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict, total=False):
    text: str
    steps: list[str]
    errors: list[str]
    summary: str


def split(state: State) -> State:
    parts = [p.strip(" -*\t") for p in state["text"].splitlines()]
    return {"steps": [p for p in parts if p]}


def validate(state: State) -> State:
    errors = []
    seen = set()
    for s in state["steps"]:
        if s.lower() in seen:
            errors.append(f"duplicate step: {s}")
        seen.add(s.lower())
    if not state["steps"]:
        errors.append("no steps found")
    return {"errors": errors}


def summarise(state: State) -> State:
    status = "ok" if not state["errors"] else f"{len(state['errors'])} problem(s)"
    return {"summary": f"{len(state['steps'])} steps, {status}"}


def build():
    g = StateGraph(State)
    g.add_node("split", split)
    g.add_node("validate", validate)
    g.add_node("summarise", summarise)
    g.add_edge(START, "split")
    g.add_edge("split", "validate")
    g.add_edge("validate", "summarise")
    g.add_edge("summarise", END)
    return g.compile()


def check(text: str) -> dict:
    return build().invoke({"text": text})
