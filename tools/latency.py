"""Summarize response time samples in milliseconds."""

import math
import statistics


def median(samples):
    """Estimate typical latency."""
    return statistics.median(samples)


def p95(samples):
    """Compute nearest rank 95th percentile."""
    return sorted(samples)[math.ceil(0.95 * len(samples)) - 1]


def spread(samples):
    """Measure distance between median and worst response."""
    return max(samples) - median(samples)
