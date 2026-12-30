FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/Nayil97/agent-lab"
LABEL org.opencontainers.image.description="agent-lab checklist tool (LangGraph) with its tests"
WORKDIR /app
RUN pip install --no-cache-dir langgraph pytest
COPY tools/ tools/
CMD ["python", "-m", "pytest", "-q", "tools/tests"]
