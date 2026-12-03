"""Resize image dimensions while preserving aspect ratio."""

import math


def ratio(data):
    """Reduce width and height to an integer ratio."""
    w, h = data["width"], data["height"]
    if not (w > 0 and h > 0):
        raise ValueError("Expected w>0 and h>0")
    d = math.gcd(w, h)
    return [w // d, h // d]


def scaled(data):
    """Compute rounded dimensions for the target width."""
    a, b = ratio(data)
    w = data["target"]
    if not (w > 0):
        raise ValueError("Expected w>0")
    return [w, max(1, round(w * b / a))]


def raw(data):
    """Estimate uncompressed RGBA bytes after resizing."""
    return math.prod(scaled(data)) * 4
