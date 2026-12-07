"""Look up indexed literature evidence and inspect records for a directed pair."""

import pyarrow.dataset as ds

from _load import (
    PAIR_KEYS, PAIR_LABELS, network_dir, pair_filter, pair_parser, positive_int,
    ranked_preview, read, scan, show,
)

SUMMARY = [
    *PAIR_LABELS, "paper_count", "occurrence_count", "numeric_occurrence_count",
    "direction_conflict",
]
EVIDENCE = [
    "pmid", "study_design", "measure", "reported_value", "reported_ci_lower",
    "reported_ci_upper", "direction", "numeric_status", "qc_status",
]


def sample(root, columns, where, args):
    if args.numeric_only:
        where = where & ds.field("reported_value").is_valid()
    return scan(root, "evidence", columns, where).head(args.rows).to_pandas()


def show_evidence(root, pair, args):
    where = (ds.field("internal_source_node_id") == pair.source_node_id) & (
        ds.field("internal_target_node_id") == pair.target_node_id
    )
    print(f"Evidence sample: {pair.source_label} -> {pair.target_label}")
    show(sample(root, EVIDENCE, where, args))


def show_links(root, args):
    relations = read(root, "relations", ["relation_id"], pair_filter(args))
    if relations.empty:
        print("Graph relations: 0; relation–evidence links: 0")
        return
    links = read(
        root, "relation_evidence", ["relation_id", "evidence_id"],
        ds.field("relation_id").isin(relations["relation_id"].tolist()),
    )
    print(f"Graph relations: {len(relations)}; relation–evidence links: {len(links)}")
    if not links.empty:
        evidence = sample(
            root, ["evidence_id", *EVIDENCE],
            ds.field("evidence_id").isin(links["evidence_id"].unique().tolist()),
            args,
        )
        show(links.merge(evidence, on="evidence_id", validate="many_to_one"), args.rows)


def main():
    parser = pair_parser(__doc__, regex=True)
    parser.add_argument("--rows", type=positive_int, help="sample this many records for the top pair")
    parser.add_argument(
        "--linked", action="store_true",
        help="with --rows, look up graph relations and follow links by evidence ID",
    )
    parser.add_argument("--numeric-only", action="store_true", help="sample records with a reported value")
    args = parser.parse_args()
    if (args.linked or args.numeric_only) and args.rows is None:
        parser.error("--linked and --numeric-only require --rows")

    root = network_dir()
    if args.linked:
        show_links(root, args)
        return

    count, pairs = ranked_preview(
        scan(root, "evidence_pairs", [*PAIR_KEYS, *SUMMARY], pair_filter(args)),
        ["paper_count", *PAIR_KEYS], [False, True, True], args.limit,
    )
    print(f"Literature pairs: {count}")
    if count:
        show(pairs[SUMMARY])
        if args.rows:
            show_evidence(root, pairs.iloc[0], args)


if __name__ == "__main__":
    main()
