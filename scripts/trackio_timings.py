"""Log checklist-tool timings to Trackio (local only, no training, no network).

Run:  pip install trackio langgraph && python scripts/trackio_timings.py
View: trackio show --project agent-lab-checklist
"""
import sys
import time
from pathlib import Path

import trackio

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from checklist_graph import check  # noqa: E402

SIZES = [1, 5, 25, 100, 500]

trackio.init(project="agent-lab-checklist", name="timings-local",
             config={"tool": "checklist_graph", "sizes": SIZES, "repeats": 20})
for n in SIZES:
    text = "\n".join(f"- step {i}" for i in range(n)) + "\n- step 0"  # one duplicate
    runs = []
    for _ in range(20):
        t = time.perf_counter()
        out = check(text)
        runs.append((time.perf_counter() - t) * 1000)
    trackio.log({"steps": n, "ms_mean": sum(runs) / len(runs), "ms_max": max(runs),
                 "errors": len(out["errors"])})
trackio.finish()
