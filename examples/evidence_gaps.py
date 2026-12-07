"""Check a directed pair for direction conflict or single-design evidence."""

from _load import PAIR_LABELS, network_dir, pair_filter, pair_parser, read, show


def main():
    args = pair_parser(__doc__).parse_args()
    cols = [
        *PAIR_LABELS, "paper_count", "study_design_count", "cross_sectional_count",
        "increase_count", "decrease_count", "no_change_count", "direction_conflict",
    ]
    rows = read(network_dir(), "evidence_pairs", cols, pair_filter(args))
    rows["cross_sectional_only"] = rows["study_design_count"].eq(1) & rows[
        "cross_sectional_count"
    ].gt(0)
    print(f"Literature pairs: {len(rows)}")
    show(rows.sort_values(PAIR_LABELS), args.limit)
    if not rows.empty:
        return

    # Query the reverse direction separately so absence stays scoped to the input.
    args.source, args.target = args.target, args.source
    reverse = read(network_dir(), "evidence_pairs", [*PAIR_LABELS], pair_filter(args))
    print(f"Literature pairs in reverse direction: {len(reverse)}")


if __name__ == "__main__":
    main()
