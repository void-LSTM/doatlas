"""Find candidate mediators by joining literature pairs A → M and M → B."""

from _load import endpoint, network_dir, pair_parser, read, show


def main():
    args = pair_parser(__doc__).parse_args()
    root = network_dir()
    left = read(
        root, "evidence_pairs", ["source_node_id", "target_node_id", "target_label", "paper_count"],
        endpoint("source", args.source, ids=args.ids),
    ).rename(columns={
        "target_node_id": "mediator_id", "target_label": "mediator",
        "paper_count": "papers_source_to_mediator",
    })
    right = read(
        root, "evidence_pairs", ["source_node_id", "target_node_id", "paper_count"],
        endpoint("target", args.target, ids=args.ids),
    ).rename(columns={
        "source_node_id": "mediator_id", "paper_count": "papers_mediator_to_target",
    })

    paths = left.merge(right, on="mediator_id")
    paths = paths.loc[
        paths["mediator_id"].ne(paths["source_node_id"]) &
        paths["mediator_id"].ne(paths["target_node_id"]) &
        paths["source_node_id"].ne(paths["target_node_id"])
    ].copy()
    papers = ["papers_source_to_mediator", "papers_mediator_to_target"]
    paths["weaker_leg"] = paths[papers].min(axis="columns")
    paths = paths.sort_values(
        ["weaker_leg", "mediator_id", "source_node_id", "target_node_id"],
        ascending=[False, True, True, True],
    )
    print(f"Candidate paths: {len(paths)}")
    show(paths[["mediator", *papers]], args.limit)


if __name__ == "__main__":
    main()
