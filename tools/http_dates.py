"""Work with UTC epoch seconds for HTTP dates."""

import email.utils


def header(seconds):
    """Format an HTTP date in GMT."""
    return email.utils.formatdate(seconds, usegmt=True)
