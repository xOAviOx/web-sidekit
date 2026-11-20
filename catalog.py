"""Look up HTTP status codes, MIME mappings and legacy HTML references."""

import argparse
import json
from pathlib import Path


def lookup(table, term):
    term = term.strip()
    if not term:
        raise ValueError("Expected a nonempty query")
    file = Path(__file__).resolve().parent / "catalog" / f"{table}.jsonl"
    matches = []
    with file.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)
            if table == "legacy":
                found = term == item["alias"] or term == item["text"]
            elif table == "mime":
                query = term.lower()
                found = (
                    "." + query.lstrip(".") in item["extensions"]
                    or query in item["media_type"].lower()
                )
            elif term.isdecimal():
                found = int(term) == item["code"]
            else:
                found = term.casefold() in item["reason"].casefold()
            if found:
                matches.append(item)
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", choices=["status", "mime", "legacy"])
    parser.add_argument("query", nargs="+")
    args = parser.parse_args()
    try:
        print(
            json.dumps(
                lookup(args.table, " ".join(args.query)), indent=2, ensure_ascii=False
            )
        )
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
