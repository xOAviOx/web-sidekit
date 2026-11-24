"""Escape text for HTML and URLs."""

import html
import urllib.parse


def content(text):
    """Escape HTML text nodes."""
    return html.escape(text, quote=False)


def attribute(text):
    """Escape content inside quoted HTML attributes."""
    return html.escape(text, quote=True)


def component(text):
    """Encode a single URL component."""
    return urllib.parse.quote(text, safe="")
