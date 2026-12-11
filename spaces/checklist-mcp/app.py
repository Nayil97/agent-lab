import gradio as gr


def check_checklist(text: str) -> dict:
    """Split a task list into steps, flag duplicates and summarise it.

    Args:
        text: Task list, one step per line. Leading "-" or "*" bullets are ignored.

    Returns:
        A dict with the cleaned steps, a list of problems and a short summary.
    """
    steps = [p.strip(" -*\t") for p in text.splitlines()]
    steps = [s for s in steps if s]
    errors, seen = [], set()
    for s in steps:
        if s.lower() in seen:
            errors.append(f"duplicate step: {s}")
        seen.add(s.lower())
    if not steps:
        errors.append("no steps found")
    status = "ok" if not errors else f"{len(errors)} problem(s)"
    return {"steps": steps, "errors": errors, "summary": f"{len(steps)} steps, {status}"}


demo = gr.Interface(
    fn=check_checklist,
    inputs=gr.Textbox(lines=6, label="Checklist"),
    outputs=gr.JSON(label="Result"),
    title="Checklist checker (MCP tool)",
    api_name="check_checklist",
)

if __name__ == "__main__":
    demo.launch(mcp_server=True)
