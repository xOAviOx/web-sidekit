import unittest

from tools import type_scale


class TestTypeScale(unittest.TestCase):
    def test_pixels(self):
        result = type_scale.pixels({"base": 10, "ratio": 2, "steps": 2})
        self.assertEqual(result, [10, 20])

    def test_rem(self):
        result = type_scale.rem({"base": 10, "ratio": 2, "steps": 2})
        self.assertEqual(len(result), 2)
        for value, target in zip(result, [1.0, 2.0], strict=True):
            self.assertAlmostEqual(value, target)

    def test_variables(self):
        result = type_scale.variables({"base": 10, "ratio": 2, "steps": 2})
        self.assertEqual(result, ["--size-0: 1rem;", "--size-1: 2rem;"])
