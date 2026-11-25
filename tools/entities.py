"""Explain encoded HTML snippets."""

import html


def decode(text):
    """Decode HTML character references once."""
    return html.unescape(text)
