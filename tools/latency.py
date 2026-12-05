"""Summarize response time samples in milliseconds."""

import statistics


def median(samples):
    """Estimate typical latency."""
    return statistics.median(samples)
