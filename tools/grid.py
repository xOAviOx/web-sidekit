"""Plan a responsive equal width grid in pixels."""


def columns(data):
    """Fit the maximum number of columns with a minimum of one."""
    w, m, g = data["width"], data["min"], data["gap"]
    if not (w > 0 and m > 0 and g >= 0):
        raise ValueError("Expected w>0 and m>0 and g>=0")
    return max(1, (w + g) // (m + g))
