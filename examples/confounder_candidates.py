"""Find literature nodes with directed claims pointing to both exposure and outcome."""

from _load import endpoint, network_dir, pair_parser, read, show


def main():
    args = pair_parser(__doc__).parse_args()
    root = network_dir()
    columns = ["source_node_id", "source_label", "target_node_id", "paper_count"]
    exposure = read(
        root, "evidence_pairs", columns, endpoint("target", args.source, ids=args.ids)
    ).rename(columns={"target_node_id": "exposure_id", "paper_count": "papers_to_exposure"})
    outcome = read(
        root, "evidence_pairs", columns, endpoint("target", args.target, ids=args.ids)
    ).drop(columns="source_label").rename(
        columns={"target_node_id": "outcome_id", "paper_count": "papers_to_outcome"}
    )

    candidates = exposure.merge(outcome, on="source_node_id")
    candidates = candidates.loc[
        candidates["source_node_id"].ne(candidates["exposure_id"]) &
        candidates["source_node_id"].ne(candidates["outcome_id"]) &
        candidates["exposure_id"].ne(candidates["outcome_id"])
    ].copy()
    papers = ["papers_to_exposure", "papers_to_outcome"]
    candidates["weaker_leg"] = candidates[papers].min(axis="columns")
    candidates = candidates.sort_values(
        ["weaker_leg", "source_node_id", "exposure_id", "outcome_id"],
        ascending=[False, True, True, True],
    )
    print(f"Candidate common-cause paths: {len(candidates)}")
    show(candidates[["source_label", *papers]], args.limit)


if __name__ == "__main__":
    main()
