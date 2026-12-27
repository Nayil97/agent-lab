import json, pathlib
D = pathlib.Path(__file__).parent.parent / "spaces" / "features-static"

def test_readme_declares_static_sdk():
    head = (D / "README.md").read_text().split("---")[1]
    assert "sdk: static" in head and "app_file: index.html" in head

def test_features_json_valid():
    rows = json.loads((D / "features.json").read_text())
    assert rows and all({"platform", "feature", "tried"} <= r.keys() for r in rows)
