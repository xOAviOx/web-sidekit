import unittest

from tools import colors


class TestColors(unittest.TestCase):
    def test_rgb(self):
        result = colors.rgb("#f00")
        self.assertEqual(result, [255, 0, 0])

    def test_hsl(self):
        result = colors.hsl("#f00")
        self.assertEqual(result, [0, 100, 50])

    def test_inverse(self):
        result = colors.inverse("#f00")
        self.assertEqual(result, "#00ffff")

    def test_luminance(self):
        result = colors.luminance("#fff")
        self.assertAlmostEqual(result, 1.0)

    def test_contrast(self):
        result = colors.contrast("#fff")
        self.assertEqual(result, {"black": 21, "white": 1})

    def test_foreground(self):
        result = colors.foreground("#fff")
        self.assertEqual(result, "black")
