import unittest

from tools import grid


class TestGrid(unittest.TestCase):
    def test_columns(self):
        result = grid.columns({"width": 340, "min": 100, "gap": 20})
        self.assertEqual(result, 3)

    def test_track(self):
        result = grid.track({"width": 340, "min": 100, "gap": 20})
        self.assertEqual(result, 100)
