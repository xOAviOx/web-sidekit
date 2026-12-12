"""Inspect CSV exports pasted as text."""

import csv
import io


def parse(text):
    """Decode rows including quoted delimiters."""
    return list(csv.reader(io.StringIO(text, newline="")))


def ragged(text):
    """Locate record indices with widths unlike the header."""
    rows = parse(text)
    return [i for i, r in enumerate(rows) if len(r) != len(rows[0])]
