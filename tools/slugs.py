"""Create readable page identifiers."""

import re
import unicodedata


def words(title):
    """Extract casefolded Unicode word groups."""
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", title).casefold())


def slug(title):
    """Join words with hyphens."""
    return "-".join(words(title))
