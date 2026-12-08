"""Work with UTC epoch seconds for HTTP dates."""

import datetime
import email.utils


def header(seconds):
    """Format an HTTP date in GMT."""
    return email.utils.formatdate(seconds, usegmt=True)


def iso(seconds):
    """Format the same instant as ISO UTC."""
    return (
        datetime.datetime.fromtimestamp(seconds, datetime.UTC)
        .isoformat()
        .replace("+00:00", "Z")
    )


def millis(seconds):
    """Convert to JavaScript milliseconds."""
    return int(seconds * 1000)
