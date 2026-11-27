import unittest

from tools import headings


class TestHeadings(unittest.TestCase):
    def test_skips(self):
        result = headings.skips([1, 3, 2, 1])
        self.assertEqual(result, [1])
