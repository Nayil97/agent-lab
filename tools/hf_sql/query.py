"""Build DuckDB SQL for Hugging Face datasets (hf:// paths).

Pure Python, no network. Docs: https://huggingface.co/docs/hub/datasets-duckdb
Run the SQL with `hf datasets sql "<sql>"` or the DuckDB CLI.
"""
import re

_REPO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$")
_SEG = re.compile(r"^[A-Za-z0-9_.-]+$")


def dataset_url(repo, config=None, split=None, parquet_branch=False):
    """hf:// glob for a dataset's parquet files.

    parquet_branch=True reads the auto-converted refs/convert/parquet files
    (`@~parquet`), laid out as <config>/<split>/*.parquet.
    """
    if not _REPO.match(repo):
        raise ValueError(f"bad repo id: {repo!r}")
    for part in (config, split):
        if part is not None and not _SEG.match(part):
            raise ValueError(f"bad path segment: {part!r}")
    if split and not config:
        raise ValueError("split needs config")
    base = f"hf://datasets/{repo}" + ("@~parquet" if parquet_branch else "")
    if config and split:
        return f"{base}/{config}/{split}/*.parquet"
    if config:
        return f"{base}/{config}/**/*.parquet"
    return f"{base}/**/*.parquet"


def select_sql(url, columns=None, where=None, limit=5):
    """SELECT over a parquet glob. `where` is trusted SQL written by the caller."""
    if "'" in url:
        raise ValueError("quote in url")
    cols = ", ".join(columns) if columns else "*"
    for c in columns or []:
        if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", c):
            raise ValueError(f"bad column: {c!r}")
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive int")
    sql = f"SELECT {cols} FROM '{url}'"
    if where:
        sql += f" WHERE {where}"
    return sql + f" LIMIT {limit}"
