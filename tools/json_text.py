"""Format and measure JSON payloads."""

import json


def compact(value):
    """Serialize without optional whitespace."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
