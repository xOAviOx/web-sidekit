"""Resolve relative document links."""

import urllib.parse


def absolute(data):
    """Expand references against a base URL."""
    return [urllib.parse.urljoin(data["base"], x) for x in data["links"]]


def external(data):
    """Select URLs on different hostnames."""
    h = urllib.parse.urlsplit(data["base"]).hostname
    return [
        u for u in absolute(data) if urllib.parse.urlsplit(u).hostname not in (None, h)
    ]
