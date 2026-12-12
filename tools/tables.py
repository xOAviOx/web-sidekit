"""Inspect CSV exports pasted as text."""

import csv
import io


def parse(text):
    """Decode rows including quoted delimiters."""
    return list(csv.reader(io.StringIO(text, newline="")))
