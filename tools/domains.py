"""Format internationalized hostnames using Python IDNA."""


def ascii_host(host):
    """Convert a Unicode host to lowercase ASCII."""
    return host.encode("idna").decode("ascii").lower()


def unicode_host(host):
    """Decode ASCII labels for human display."""
    return ascii_host(host).encode().decode("idna")


def labels(host):
    """List labels from top level inward."""
    return ascii_host(host).rstrip(".").split(".")[::-1]
