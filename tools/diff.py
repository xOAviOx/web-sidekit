"""Compare two plain text page versions."""

import difflib


def changes(versions):
    """Generate unified diff lines."""
    a, b = versions
    return list(
        difflib.unified_diff(
            a.splitlines(),
            b.splitlines(),
            fromfile="before",
            tofile="after",
            lineterm="",
        )
    )


def similarity(versions):
    """Estimate line similarity using matching blocks."""
    a, b = versions
    return difflib.SequenceMatcher(
        None, a.splitlines(), b.splitlines(), autojunk=False
    ).ratio()
