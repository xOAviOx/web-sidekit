"""Inspect JSON arrays of API records."""


def fields(rows):
    """List every observed field name."""
    return sorted({k for row in rows for k in row})
