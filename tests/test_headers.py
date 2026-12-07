import unittest

from tools import headers


class TestHeaders(unittest.TestCase):
    def test_normalized(self):
        result = headers.normalized([["X-A", "1"], ["x-a", "2"]])
        self.assertEqual(result, [["x-a", "1"], ["x-a", "2"]])

    def test_duplicates(self):
        result = headers.duplicates([["X-A", "1"], ["x-a", "2"]])
        self.assertEqual(result, ["x-a"])

    def test_size(self):
        result = headers.size([["X-A", "1"], ["x-a", "2"]])
        self.assertEqual(result, 18)
