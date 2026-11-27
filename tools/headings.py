"""Audit ordered heading levels."""

import itertools


def skips(levels):
    """Locate downward hierarchy jumps larger than one."""
    return [i for i, (a, b) in enumerate(itertools.pairwise(levels), 1) if b > a + 1]


def roots(levels):
    """Locate all level one headings."""
    return [i for i, n in enumerate(levels) if n == 1]


def outline(levels):
    """Render a plain text indent preview."""
    return ["  " * (n - 1) + "h" + str(n) for n in levels]
