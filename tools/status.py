"""Summarize HTTP response codes."""

import collections


def classes(codes):
    """Group counts by status family."""
    if not (all(100 <= c < 600 for c in codes)):
        raise ValueError("Expected all(100<=c<600 for c in codes)")
    return dict(collections.Counter(f"{c // 100}xx" for c in codes))
