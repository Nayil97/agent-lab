"""Build a private Hugging Face collection from a list of Daily Papers.

`plan_items` is pure (testable). `main` needs `huggingface_hub` and an HF_TOKEN
and is meant to be run by the owner, not by the daily agent.
"""
import re

ARXIV_ID = re.compile(r"^\d{4}\.\d{4,5}$")


def plan_items(papers, min_upvotes=30, limit=10):
    """Keep valid arXiv ids above an upvote threshold, deduplicated, best first."""
    seen, out = set(), []
    for p in sorted(papers, key=lambda p: -p.get("upvotes", 0)):
        pid = p.get("id", "")
        if not ARXIV_ID.match(pid) or pid in seen or p.get("upvotes", 0) < min_upvotes:
            continue
        seen.add(pid)
        out.append({"item_id": pid, "item_type": "paper", "note": p.get("title", "")[:200]})
        if len(out) == limit:
            break
    return out


def main(papers, title="Agent papers"):
    from huggingface_hub import add_collection_item, create_collection

    coll = create_collection(title=title, private=True, exists_ok=True)
    for it in plan_items(papers):
        add_collection_item(coll.slug, exists_ok=True, **it)
    return coll.slug
