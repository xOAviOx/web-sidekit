import unittest

from tools import pagination


class TestPagination(unittest.TestCase):
    def test_pages(self):
        result = pagination.pages({"count": 13, "size": 5, "page": 3})
        self.assertEqual(result, 3)

    def test_window(self):
        result = pagination.window({"count": 13, "size": 5, "page": 3})
        self.assertEqual(result, {"offset": 10, "limit": 3})

    def test_neighbors(self):
        result = pagination.neighbors({"count": 13, "size": 5, "page": 3})
        self.assertEqual(result, [1, 2, 3])
