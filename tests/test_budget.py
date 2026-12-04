import unittest

from tools import budget


class TestBudget(unittest.TestCase):
    def test_total(self):
        result = budget.total({"limit": 200, "files": {"a": 100, "b": 120}})
        self.assertEqual(result, 220)

    def test_excess(self):
        result = budget.excess({"limit": 200, "files": {"a": 100, "b": 120}})
        self.assertEqual(result, 20)

    def test_largest(self):
        result = budget.largest({"limit": 200, "files": {"a": 100, "b": 120}})
        self.assertEqual(result, ["b", "a"])
