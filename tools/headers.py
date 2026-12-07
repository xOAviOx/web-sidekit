"""Inspect HTTP header name and value pairs."""


def normalized(pairs):
    """Lowercase field names and trim values."""
    return [[k.lower(), v.strip()] for k, v in pairs]
