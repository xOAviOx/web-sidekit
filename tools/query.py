"""Inspect a raw form query without a question mark."""

import urllib.parse


def pairs(query):
    """Decode ordered key and value pairs."""
    return [
        list(pair) for pair in urllib.parse.parse_qsl(query, keep_blank_values=True)
    ]


def grouped(query):
    """Collect all values for each name."""
    return urllib.parse.parse_qs(query, keep_blank_values=True)
