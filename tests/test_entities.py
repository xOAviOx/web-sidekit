import unittest

from tools import entities


class TestEntities(unittest.TestCase):
    def test_decode(self):
        result = entities.decode("a &amp; b &amp; c")
        self.assertEqual(result, "a & b & c")

    def test_references(self):
        result = entities.references("a &amp; b &amp; c")
        self.assertEqual(result, ["&amp;", "&amp;"])

    def test_frequency(self):
        result = entities.frequency("a &amp; b &amp; c")
        self.assertEqual(result, {"&amp;": 2})
