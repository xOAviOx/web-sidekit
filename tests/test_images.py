import unittest

from tools import images


class TestImages(unittest.TestCase):
    def test_ratio(self):
        result = images.ratio({"width": 600, "height": 400, "target": 300})
        self.assertEqual(result, [3, 2])
