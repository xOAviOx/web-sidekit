"""Browse named examples or pipe their input to run.py."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "examples"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "project", nargs="?", choices=sorted(p.stem for p in ROOT.glob("*.json"))
    )
    parser.add_argument("case", nargs="?")
    parser.add_argument("--input-only", action="store_true", help="Emit raw JSON input")
    args = parser.parse_args()
    if not args.project:
        for path in sorted(ROOT.glob("*.json")):
            print(path.stem)
        return
    cases = json.loads((ROOT / f"{args.project}.json").read_text(encoding="utf-8"))
    if not args.case:
        for name, case in cases.items():
            print(f"{name:28}", ", ".join(case["output"]))
        return
    if args.case not in cases:
        parser.error("available examples: " + ", ".join(cases))
    record = cases[args.case]
    print(
        json.dumps(
            record["input"] if args.input_only else record, indent=2, ensure_ascii=False
        )
    )


if __name__ == "__main__":
    main()
