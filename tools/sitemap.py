"""Prepare XML entries for small URL lists."""

import urllib.parse
import xml.sax.saxutils


def unique(urls):
    """Strip fragments and deduplicate in order."""
    return list(dict.fromkeys(urllib.parse.urldefrag(u).url for u in urls))


def invalid(urls):
    """Flag entries without an HTTP scheme or hostname."""
    return [
        u
        for u in unique(urls)
        if urllib.parse.urlsplit(u).scheme not in ("http", "https")
        or not urllib.parse.urlsplit(u).hostname
    ]


def entries(urls):
    """Format escaped URL entries for a sitemap body."""
    if not (len(invalid(urls)) == 0):
        raise ValueError("Expected len(invalid(urls))==0")
    return [
        "<url><loc>" + xml.sax.saxutils.escape(u) + "</loc></url>" for u in unique(urls)
    ]
