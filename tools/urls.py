"""Inspect and clean web links."""

import urllib.parse


def parts(url):
    """Separate URL components."""
    return dict(urllib.parse.urlsplit(url)._asdict())


def host(url):
    """Extract a lowercase hostname without port."""
    return urllib.parse.urlsplit(url).hostname


def defrag(url):
    """Remove the fragment while preserving query parameters."""
    return urllib.parse.urldefrag(url).url
