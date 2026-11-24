"""Escape text for HTML and URLs."""

import html


def content(text):
    """Escape HTML text nodes."""
    return html.escape(text, quote=False)
