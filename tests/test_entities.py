import unittest

from tools import entities


class TestEntities(unittest.TestCase):
    def test_decode(self):
        result = entities.decode("a &amp; b &amp; c")
        self.assertEqual(result, "a & b & c")
