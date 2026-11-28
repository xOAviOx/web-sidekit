"""Review image alternative text fields."""


def missing(images):
    """Locate images without an alt key."""
    return [i for i, x in enumerate(images) if "alt" not in x]
