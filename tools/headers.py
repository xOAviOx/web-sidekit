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
