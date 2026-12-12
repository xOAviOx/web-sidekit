"""Inspect CSV exports pasted as text."""

import collections
import csv
import io


def parse(text):
    """Decode rows including quoted delimiters."""
    return list(csv.reader(io.StringIO(text, newline="")))


def ragged(text):
    """Locate record indices with widths unlike the header."""
    rows = parse(text)
    return [i for i, r in enumerate(rows) if len(r) != len(rows[0])]


def columns(text):
    """Detect repeated header names."""
    rows = parse(text)
    return [k for k, n in collections.Counter(rows[0]).items() if n > 1] if rows else []
