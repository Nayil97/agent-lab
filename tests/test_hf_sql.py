import pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools" / "hf_sql"))
from query import dataset_url, select_sql


def test_urls():
    assert dataset_url("stanfordnlp/imdb") == "hf://datasets/stanfordnlp/imdb/**/*.parquet"
    assert dataset_url("ibm/duorc", "ParaphraseRC", "test", True) == \
        "hf://datasets/ibm/duorc@~parquet/ParaphraseRC/test/*.parquet"


def test_rejects_bad_input():
    for args in [("a b/c",), ("x/y", None, "train"), ("x/y", "../z")]:
        with pytest.raises(ValueError):
            dataset_url(*args)


def test_select():
    u = dataset_url("stanfordnlp/imdb", "plain_text", "test", True)
    assert select_sql(u, ["label"], "label = 1", 3) == \
        f"SELECT label FROM '{u}' WHERE label = 1 LIMIT 3"
    with pytest.raises(ValueError):
        select_sql(u, ["a;drop"])
    with pytest.raises(ValueError):
        select_sql(u, limit=0)
