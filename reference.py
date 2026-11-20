"""Search the bundled offline reference. All output is JSON."""

import argparse
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "reference"


def records():
    for part in sorted(SOURCE.glob("*.jsonl")):
        with part.open(encoding="utf-8") as stream:
            for line in stream:
                yield from json.loads(line)["entries"]


def find(query):
    """Use exact identifiers first, then match all terms by substring."""
    query = query.strip()
    if not query:
        raise ValueError("Supply a search term")
    if query.startswith("&") and query.endswith(";"):
        yield from (r for r in records() if query in r["entities"])
        return
    if query.upper().startswith("U+"):
        point = f"U+{int(query.partition('+')[2], 16):04X}"
        yield from (r for r in records() if point in r["points"])
        return
    if len(query) == 1:
        yield from (r for r in records() if r["text"] == query)
        return
    terms = query.casefold().split()
    for row in records():
        fields = [str(v).casefold() for v in row.values()]
        if all(any(term in field for field in fields) for term in terms):
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "query",
        nargs="+",
        help="entity name, Unicode character, code point or keywords",
    )
    parser.add_argument(
        "--limit", type=int, default=10, help="Maximum results (default 10)"
    )
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Expected a positive limit")
    try:
        result = list(find(" ".join(args.query)))
    except ValueError as error:
        parser.error(str(error))
    print(
        json.dumps(
            {"total": len(result), "results": result[: args.limit]},
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
