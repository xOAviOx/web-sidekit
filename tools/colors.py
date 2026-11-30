"""Convert CSS hex colors without alpha."""

import colorsys
import re


def rgb(color):
    """Expand three or six digit colors into RGB channels."""
    if not (re.fullmatch("#(?:[0-9a-fA-F]{3}){1,2}", color)):
        raise ValueError("Expected re.fullmatch('#(?:[0-9a-fA-F]{3}){1,2}',color)")
    s = color[1:]
    return list(bytes.fromhex("".join(c * 2 for c in s) if len(s) == 3 else s))


def hsl(color):
    """Convert to degrees and percentage HSL components."""
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in rgb(color)))
    return [round(h * 360, 3), round(s * 100, 3), round(l * 100, 3)]


def inverse(color):
    """Invert RGB channels and output full hex."""
    return "#" + bytes(255 - x for x in rgb(color)).hex()


def luminance(color):
    """Compute relative luminance in sRGB."""
    c = [v / 255 for v in rgb(color)]
    return sum(
        w * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
        for w, v in zip((0.2126, 0.7152, 0.0722), c)
    )


def contrast(color):
    """Compute contrast ratios against black and white."""
    l = luminance(color)
    return {"black": round((l + 0.05) / 0.05, 3), "white": round(1.05 / (l + 0.05), 3)}


def foreground(color):
    """Choose black or white text by higher contrast."""
    scores = contrast(color)
    return max(scores, key=scores.__getitem__)
