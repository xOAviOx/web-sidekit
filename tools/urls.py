"""Inspect and clean web links."""

import urllib.parse


def parts(url):
    """Separate URL components."""
    return dict(urllib.parse.urlsplit(url)._asdict())
