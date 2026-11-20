import unittest

from tools import query


class TestQuery(unittest.TestCase):
    def test_pairs(self):
        result = query.pairs("k=a+b&k=x&t=")
        self.assertEqual(result, [["k", "a b"], ["k", "x"], ["t", ""]])

    def test_grouped(self):
        result = query.grouped("k=a+b&k=x&t=")
        self.assertEqual(result, {"k": ["a b", "x"], "t": [""]})

    def test_repeated(self):
        result = query.repeated("k=a+b&k=x&t=")
        self.assertEqual(result, ["k"])
