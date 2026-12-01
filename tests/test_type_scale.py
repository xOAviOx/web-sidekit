import unittest

from tools import type_scale


class TestTypeScale(unittest.TestCase):
    def test_pixels(self):
        result = type_scale.pixels({"base": 10, "ratio": 2, "steps": 2})
        self.assertEqual(result, [10, 20])
