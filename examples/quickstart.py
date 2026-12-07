"""Look up directed graph relations by exact labels or node IDs."""

from _load import network_dir, pair_filter, pair_parser, read, show


def main():
    args = pair_parser(__doc__).parse_args()
    columns = [
        "source_label", "target_label", "relation_id", "equation_type",
        "effect_record_count", "pair_paper_count",
    ]
    rows = read(network_dir(), "relations", columns, pair_filter(args))
    print(f"Graph relations: {len(rows)}")
    show(rows.sort_values("relation_id"), args.limit)


if __name__ == "__main__":
    main()
