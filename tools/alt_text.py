"""Review image alternative text fields."""


def missing(images):
    """Locate images without an alt key."""
    return [i for i, x in enumerate(images) if "alt" not in x]


def empty(images):
    """Locate intentionally blank or whitespace only alternatives."""
    return [i for i, x in enumerate(images) if "alt" in x and not x["alt"].strip()]
