import unittest

from tools import headings


class TestHeadings(unittest.TestCase):
    def test_skips(self):
        result = headings.skips([1, 3, 2, 1])
        self.assertEqual(result, [1])

    def test_roots(self):
        result = headings.roots([1, 3, 2, 1])
        self.assertEqual(result, [0, 3])

    def test_outline(self):
        result = headings.outline([1, 3, 2, 1])
        self.assertEqual(result, ["h1", "    h3", "  h2", "h1"])
