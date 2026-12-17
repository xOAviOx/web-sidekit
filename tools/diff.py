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


def added(versions):
    """Extract inserted lines including replacement text."""
    a, b = versions
    return [
        x[2:]
        for x in difflib.ndiff(a.splitlines(), b.splitlines())
        if x.startswith("+ ")
    ]
