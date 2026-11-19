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


def clean(url):
    """Drop campaign parameters and reencode form fields."""
    p = urllib.parse.urlsplit(url)
    skip = set(tracking(url))
    return p._replace(
        query=urllib.parse.urlencode(
            [
                (k, v)
                for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
                if k not in skip
            ]
        )
    ).geturl()


def segments(url):
    """Decode path segments ignoring empty separators."""
    return [urllib.parse.unquote(p) for p in parts(url)["path"].split("/") if p]
