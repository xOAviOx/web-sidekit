"""Embed short UTF8 text assets as data URLs."""

import base64
import urllib.parse


def percent(text):
    """Build a percent encoded text URL."""
    return "data:text/plain;charset=utf-8," + urllib.parse.quote(text, safe="")


def encoded(text):
    """Build a base64 text URL."""
    return (
        "data:text/plain;charset=utf-8;base64,"
        + base64.b64encode(text.encode()).decode()
    )


def shortest(text):
    """Choose the shorter representation."""
    return min((percent(text), encoded(text)), key=len)
