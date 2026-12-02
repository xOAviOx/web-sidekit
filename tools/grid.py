"""Plan a responsive equal width grid in pixels."""


def columns(data):
    """Fit the maximum number of columns with a minimum of one."""
    w, m, g = data["width"], data["min"], data["gap"]
    if not (w > 0 and m > 0 and g >= 0):
        raise ValueError("Expected w>0 and m>0 and g>=0")
    return max(1, (w + g) // (m + g))


def track(data):
    """Calculate actual width allowing a single column to shrink."""
    n = columns(data)
    return (data["width"] - (n - 1) * data["gap"]) / n


def next_width(data):
    """Find the breakpoint for an extra column."""
    n = columns(data)
    return (n + 1) * data["min"] + n * data["gap"]
