"""Format internationalized hostnames using Python IDNA."""


def ascii_host(host):
    """Convert a Unicode host to lowercase ASCII."""
    return host.encode("idna").decode("ascii").lower()
