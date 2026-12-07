"""Locate the public release and read projected Parquet tables."""

import argparse
import os
from pathlib import Path

import pandas as pd
import pyarrow.compute as pc
import pyarrow.dataset as ds

REPO_ID = "DoAtlas/doatlas-literature-network"
PAIR_KEYS = ["source_node_id", "target_node_id"]
PAIR_LABELS = ["source_label", "target_label"]


def network_dir():
    """Use a local release when configured, otherwise download the dataset files."""
    local = os.environ.get("DOATLAS_NETWORK_DIR")
    if local is not None:
        if not local or not Path(local).expanduser().is_dir():
            raise SystemExit("DOATLAS_NETWORK_DIR must point to a release folder.")
        return Path(local).expanduser()

    from huggingface_hub import snapshot_download

    return Path(snapshot_download(
        repo_id=REPO_ID,
        repo_type="dataset",
        allow_patterns=["*.parquet", "README.md", "LICENSE", "MANIFEST.sha256"],
    ))


def scan(root, table, columns, where=None):
    """Project columns and filter in Arrow before converting results to pandas."""
    return ds.dataset(root / f"{table}.parquet", format="parquet").scanner(
        columns=columns, filter=where, batch_size=32_768,
        batch_readahead=1, fragment_readahead=1,
    )


def read(root, table, columns, where=None):
    return scan(root, table, columns, where).to_table().to_pandas()


def match(column, query, *, regex=False):
    field = ds.field(column)
    if regex:
        return pc.match_substring_regex(field, query, ignore_case=True)
    return pc.utf8_lower(field) == query.lower()


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def pair_parser(description, *, regex=False, limit=5):
    parser = argparse.ArgumentParser(description=description)
    query = "label or exact node ID"
    parser.add_argument("source", help=f"exposure {query}")
    parser.add_argument("target", help=f"outcome {query}")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--ids", action="store_true", help="match exact node IDs")
    if regex:
        modes.add_argument("--regex", action="store_true", help="search labels with regex")
    parser.add_argument("--limit", type=positive_int, default=limit, help="maximum rows to show")
    return parser


def endpoint(side, query, *, ids=False, regex=False):
    if ids:
        return ds.field(f"{side}_node_id") == query
    return match(f"{side}_label", query, regex=regex)


def pair_filter(args):
    regex = getattr(args, "regex", False)
    return endpoint("source", args.source, ids=args.ids, regex=regex) & endpoint(
        "target", args.target, ids=args.ids, regex=regex
    )


def ranked_preview(scanner, sort_by, ascending, limit):
    """Count matching rows and keep a bounded preview in a defined order."""
    count = 0
    preview = pd.DataFrame()
    for batch in scanner.to_batches():
        frame = batch.to_pandas()
        count += len(frame)
        if not frame.empty:
            preview = pd.concat([preview, frame], ignore_index=True).sort_values(
                sort_by, ascending=ascending
            ).head(limit)
    return count, preview


def show(frame, limit=None):
    if not frame.empty:
        print(frame.head(limit).to_string(index=False, na_rep="—"))
