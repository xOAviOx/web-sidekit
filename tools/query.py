"""Inspect a raw form query without a question mark."""

import urllib.parse


def pairs(query):
    """Decode ordered key and value pairs."""
    return [
        list(pair) for pair in urllib.parse.parse_qsl(query, keep_blank_values=True)
    ]
