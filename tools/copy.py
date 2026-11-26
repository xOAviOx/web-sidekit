"""Estimate space and reading effort for page copy."""

import math


def words(text):
    """Count whitespace separated tokens."""
    return len(text.split())


def seconds(text):
    """Estimate reading seconds at 200 words per minute."""
    return math.ceil(words(text) * 60 / 200)
