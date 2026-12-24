import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools" / "hf_webhook"))
from handler import verify_secret, broad_scope, summarize


def test_secret():
    assert verify_secret("abc", "abc")
    assert not verify_secret("abd", "abc")
    assert not verify_secret(None, "abc")
    assert not verify_secret("abc", "")


def test_unknown_scope_falls_back():
    assert broad_scope("repo.config.dois") == "repo.config"
    assert broad_scope("something.new") == "something.new"


def test_summary_pr():
    p = {"event": {"action": "create", "scope": "discussion"},
         "repo": {"type": "model", "name": "u/r"},
         "discussion": {"num": 19, "isPullRequest": True}}
    assert summarize(p) == "model u/r: discussion/create PR #19"


def test_summary_refs_and_malformed():
    p = {"event": {"action": "update", "scope": "repo.content"},
         "repo": {"type": "dataset", "name": "u/d"},
         "updatedRefs": [{"ref": "refs/heads/main", "oldSha": "a", "newSha": "b"}]}
    assert summarize(p) == "dataset u/d: repo.content/update refs=refs/heads/main"
    assert summarize({}) is None
