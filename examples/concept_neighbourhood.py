"""Show incoming and outgoing relation edges for an exact concept label or ID."""

import argparse

from _load import PAIR_KEYS, PAIR_LABELS, endpoint, network_dir, positive_int, read, show


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("concept", help="exact concept label or node ID")
    parser.add_argument("--id", action="store_true", help="match an exact node ID")
    parser.add_argument("--limit", type=positive_int, default=6, help="maximum rows to show")
    parser.add_argument("--csv", action="store_true", help="write the preview as an edge-list CSV")
    args = parser.parse_args()

    outgoing = endpoint("source", args.concept, ids=args.id)
    incoming = endpoint("target", args.concept, ids=args.id)
    columns = [*PAIR_KEYS, *PAIR_LABELS, "relation_id", "equation_type", "pair_paper_count"]
    edges = read(network_dir(), "relations", columns, outgoing | incoming)
    preview = edges.sort_values(["pair_paper_count", "relation_id"], ascending=[False, True])
    if args.csv:
        print(preview.head(args.limit).to_csv(index=False), end="")
    else:
        print(f"Incident graph relations: {len(edges)}")
        pairs = preview.drop_duplicates(PAIR_KEYS)
        print(f"Incident directed pairs: {len(pairs)}")
        show(pairs[[*PAIR_LABELS, "pair_paper_count"]], args.limit)


if __name__ == "__main__":
    main()
