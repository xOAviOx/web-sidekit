"""Build page controls for an offset API."""


def pages(data):
    """Count pages at the requested size."""
    if not (data["size"] > 0 and data["count"] >= 0):
        raise ValueError("Expected data['size']>0 and data['count']>=0")
    return (data["count"] + data["size"] - 1) // data["size"]


def window(data):
    """Convert a one based page to offset and limit."""
    if not (1 <= data["page"] <= pages(data)):
        raise ValueError("Expected 1<=data['page']<=pages(data)")
    start = (data["page"] - 1) * data["size"]
    return {"offset": start, "limit": min(data["size"], data["count"] - start)}
