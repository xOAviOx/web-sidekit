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


def tracking(url):
    """Identify common campaign parameters."""
    return [
        k
        for k, v in urllib.parse.parse_qsl(parts(url)["query"], keep_blank_values=True)
        if k.lower().startswith("utm_") or k.lower() in ("gclid", "fbclid")
    ]
