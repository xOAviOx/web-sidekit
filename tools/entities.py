"""Explain encoded HTML snippets."""

import html
import re


def decode(text):
    """Decode HTML character references once."""
    return html.unescape(text)


def references(text):
    """List semicolon terminated entity spellings."""
    return re.findall(r"&(?:#\d+|#[xX][\da-fA-F]+|[A-Za-z][A-Za-z0-9]*);", text)
