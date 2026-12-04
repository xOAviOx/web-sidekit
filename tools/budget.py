"""Audit an uncompressed asset budget in bytes."""


def total(data):
    """Sum all resource sizes."""
    return sum(data["files"].values())


def excess(data):
    """Calculate bytes above budget."""
    return max(0, total(data) - data["limit"])


def largest(data):
    """Sort paths by descending size."""
    return sorted(data["files"], key=data["files"].__getitem__, reverse=True)
