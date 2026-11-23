"""Create readable page identifiers."""

import re
import unicodedata
import urllib.parse


def words(title):
    """Extract casefolded Unicode word groups."""
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", title).casefold())


def slug(title):
    """Join words with hyphens."""
    return "-".join(words(title))


def path(title):
    """Percent encode the slug as one path segment."""
    return "/" + urllib.parse.quote(slug(title), safe="")
