from tools.hf_collection.plan import plan_items

P = [
    {"id": "2612.31967", "upvotes": 71, "title": "A"},
    {"id": "2612.31967", "upvotes": 71, "title": "dup"},
    {"id": "bad-id", "upvotes": 99, "title": "B"},
    {"id": "2612.32186", "upvotes": 5, "title": "low"},
    {"id": "2612.39353", "upvotes": 47, "title": "C"},
]


def test_filters_dedups_sorts():
    got = [i["item_id"] for i in plan_items(P)]
    assert got == ["2612.31967", "2612.39353"]


def test_limit():
    assert len(plan_items(P, min_upvotes=0, limit=1)) == 1
