"""Format and measure JSON payloads."""

import json


def compact(value):
    """Serialize without optional whitespace."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def stable(value):
    """Sort object keys recursively for readable snapshots."""
    return json.dumps(
        value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False
    )


def saving(value):
    """Measure UTF8 bytes saved versus indented output."""
    return len(stable(value).encode()) - len(compact(value).encode())
