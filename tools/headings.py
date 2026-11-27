"""Audit ordered heading levels."""

import itertools


def skips(levels):
    """Locate downward hierarchy jumps larger than one."""
    return [i for i, (a, b) in enumerate(itertools.pairwise(levels), 1) if b > a + 1]
