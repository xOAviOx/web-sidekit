import unittest

from tools import tables


class TestTables(unittest.TestCase):
    def test_parse(self):
        result = tables.parse("a,b\n1,2\n3")
        self.assertEqual(result, [["a", "b"], ["1", "2"], ["3"]])

    def test_ragged(self):
        result = tables.ragged("a,b\n1,2\n3")
        self.assertEqual(result, [2])

    def test_columns(self):
        result = tables.columns("a,b\n1,2\n3")
        self.assertEqual(result, [])
