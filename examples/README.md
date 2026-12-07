# Runnable examples

[中文](README_zh.md)

Run the examples from the repository root.

```sh
python -m pip install -r examples/requirements.txt
export DOATLAS_NETWORK_DIR="/path/to/literature-network"
```

Point `DOATLAS_NETWORK_DIR` to a directory containing the release Parquet files for offline use. Leave it unset to fetch the cached dataset snapshot from Hugging Face via `huggingface_hub`. The CLI options are listed with `--help`.

| Script | What it reads |
| --- | --- |
| [quickstart.py](quickstart.py) | Graph relations for an ordered concept pair. |
| [evidence_for_pair.py](evidence_for_pair.py) | Pair summaries and optional PubMed-linked evidence samples. Use `--linked --rows N` to follow relation links or `--numeric-only --rows N` to sample records with reported values. |
| [concept_neighbourhood.py](concept_neighbourhood.py) | Incoming and outgoing relations for a concept. Use `--csv` for an edge list with relation and node IDs. |
| [candidate_paths.py](candidate_paths.py) | Pairs joined through a possible intermediate concept. |
| [confounder_candidates.py](confounder_candidates.py) | Pairs with a possible common upstream concept. |
| [evidence_gaps.py](evidence_gaps.py) | Reported direction conflict, cross-sectional-only evidence, or missing pair coverage. |

Pair scripts match whole labels without regard to case. Use `--ids` for exact node IDs or `--regex` in `evidence_for_pair.py` for a search across labels. The neighbourhood script takes `--id` for an exact node ID. Labels and punctuation can differ across tables. Use the directed node keys for joins.

See the [manual](../docs/manual.md) for verified commands and the [applications guide](../docs/applications.md) for worked examples.
