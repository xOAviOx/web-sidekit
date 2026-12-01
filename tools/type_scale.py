"""Build a modular CSS type scale."""


def pixels(data):
    """Generate sizes starting at the base."""
    if not (data["base"] > 0 and data["ratio"] > 0 and 0 <= data["steps"] <= 100):
        raise ValueError(
            "Expected data['base']>0 and data['ratio']>0 and 0<=data['steps']<=100"
        )
    return [round(data["base"] * data["ratio"] ** i, 3) for i in range(data["steps"])]


def rem(data):
    """Convert sizes using the base as the root font size."""
    return [round(x / data["base"], 4) for x in pixels(data)]


def variables(data):
    """Generate CSS custom property declarations."""
    return [f"--size-{i}: {x:g}rem;" for i, x in enumerate(rem(data))]
