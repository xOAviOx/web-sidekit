"""Inspect HTTP header name and value pairs."""

import collections


def normalized(pairs):
    """Lowercase field names and trim values."""
    return [[k.lower(), v.strip()] for k, v in pairs]


def duplicates(pairs):
    """Find repeated field names ignoring case."""
    return [
        k
        for k, n in collections.Counter(k for k, v in normalized(pairs)).items()
        if n > 1
    ]


def size(pairs):
    """Estimate HTTP 1 header bytes with Latin1 and final CRLF."""
    return 2 + sum(
        len(k.encode("ascii")) + len(v.encode("latin1")) + 4 for k, v in pairs
    )
