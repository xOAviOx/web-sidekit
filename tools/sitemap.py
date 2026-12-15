"""Prepare XML entries for small URL lists."""

import urllib.parse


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
