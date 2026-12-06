"""Summarize HTTP response codes."""

import collections


def classes(codes):
    """Group counts by status family."""
    if not (all(100 <= c < 600 for c in codes)):
        raise ValueError("Expected all(100<=c<600 for c in codes)")
    return dict(collections.Counter(f"{c // 100}xx" for c in codes))


def errors(codes):
    """Measure fraction of client and server errors."""
    c = classes(codes)
    return (c.get("4xx", 0) + c.get("5xx", 0)) / len(codes)


def redirects(codes):
    """Locate common redirect responses."""
    return [i for i, c in enumerate(codes) if c in (301, 302, 303, 307, 308)]
