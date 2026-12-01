"""Build a modular CSS type scale."""


def pixels(data):
    """Generate sizes starting at the base."""
    if not (data["base"] > 0 and data["ratio"] > 0 and 0 <= data["steps"] <= 100):
        raise ValueError(
            "Expected data['base']>0 and data['ratio']>0 and 0<=data['steps']<=100"
        )
    return [round(data["base"] * data["ratio"] ** i, 3) for i in range(data["steps"])]
