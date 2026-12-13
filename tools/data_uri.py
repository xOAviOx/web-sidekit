"""Embed short UTF8 text assets as data URLs."""

import urllib.parse


def percent(text):
    """Build a percent encoded text URL."""
    return "data:text/plain;charset=utf-8," + urllib.parse.quote(text, safe="")
