import unittest

from tools import query


class TestQuery(unittest.TestCase):
    def test_pairs(self):
        result = query.pairs("k=a+b&k=x&t=")
        self.assertEqual(result, [["k", "a b"], ["k", "x"], ["t", ""]])
