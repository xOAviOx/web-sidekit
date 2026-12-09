"""Build page controls for an offset API."""


def pages(data):
    """Count pages at the requested size."""
    if not (data["size"] > 0 and data["count"] >= 0):
        raise ValueError("Expected data['size']>0 and data['count']>=0")
    return (data["count"] + data["size"] - 1) // data["size"]
