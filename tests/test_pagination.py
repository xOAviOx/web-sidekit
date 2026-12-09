import unittest

from tools import pagination


class TestPagination(unittest.TestCase):
    def test_pages(self):
        result = pagination.pages({"count": 13, "size": 5, "page": 3})
        self.assertEqual(result, 3)
