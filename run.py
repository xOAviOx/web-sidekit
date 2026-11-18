"""Run offline tools with JSON from an argument or standard input."""

import argparse
import importlib
import inspect
import json
import sys
from pathlib import Path


def commands(project):
    module = importlib.import_module("tools." + project)
    return {
        name: fn
        for name, fn in inspect.getmembers(module, inspect.isfunction)
        if fn.__module__ == module.__name__ and not name.startswith("_")
    }


def main():
    projects = sorted(
        p.stem
        for p in Path(__file__).with_name("tools").glob("*.py")
        if not p.name.startswith("_")
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", choices=projects)
    parser.add_argument("command", nargs="?")
    parser.add_argument("data", nargs="?", help="JSON input (defaults to stdin)")
    args = parser.parse_args()
    if not args.project:
        for project in projects:
            print(f"{project:18} {importlib.import_module('tools.' + project).__doc__}")
        return
    actions = commands(args.project)
    if not args.command:
        for name, fn in actions.items():
            print(f"{name:18} {fn.__doc__}")
        return
    if args.command not in actions:
        parser.error("choose from " + ", ".join(actions))
    try:
        value = json.loads(args.data if args.data is not None else sys.stdin.read())
        result = actions[args.command](value)
        print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    except (
        ValueError,
        ArithmeticError,
        LookupError,
        TypeError,
        AttributeError,
        UnicodeError,
    ) as exc:
        parser.error(
            f"{args.project}/{args.command} cannot process input ({exc}). Check guides/{args.project}.md"
        )


if __name__ == "__main__":
    main()
