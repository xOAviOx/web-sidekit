"""Inspect JSON arrays of API records."""


def fields(rows):
    """List every observed field name."""
    return sorted({k for row in rows for k in row})


def common(rows):
    """Find fields present in every record."""
    return sorted(set.intersection(*(set(r) for r in rows))) if rows else []


def missing(rows):
    """Count absent keys independently of explicit nulls."""
    return {k: sum(k not in row for row in rows) for k in fields(rows)}
