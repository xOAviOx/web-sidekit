"""Prepare XML entries for small URL lists."""

import urllib.parse


def unique(urls):
    """Strip fragments and deduplicate in order."""
    return list(dict.fromkeys(urllib.parse.urldefrag(u).url for u in urls))
