"""Resolve relative document links."""

import urllib.parse


def absolute(data):
    """Expand references against a base URL."""
    return [urllib.parse.urljoin(data["base"], x) for x in data["links"]]
