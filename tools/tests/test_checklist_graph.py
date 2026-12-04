import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checklist_graph import check


def test_ok():
    r = check("- a\n- b\n")
    assert r["steps"] == ["a", "b"] and r["errors"] == []
    assert r["summary"] == "2 steps, ok"


def test_duplicates():
    r = check("a\nA")
    assert r["errors"] == ["duplicate step: A"]
    assert "1 problem" in r["summary"]


def test_empty():
    r = check("  \n")
    assert r["errors"] == ["no steps found"]
