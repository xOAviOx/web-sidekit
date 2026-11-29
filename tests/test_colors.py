import unittest

from tools import colors


class TestColors(unittest.TestCase):
    def test_rgb(self):
        result = colors.rgb("#f00")
        self.assertEqual(result, [255, 0, 0])
