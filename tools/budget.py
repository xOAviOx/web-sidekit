"""Audit an uncompressed asset budget in bytes."""


def total(data):
    """Sum all resource sizes."""
    return sum(data["files"].values())
