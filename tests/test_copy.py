import unittest

from tools import copy


class TestCopy(unittest.TestCase):
    def test_words(self):
        result = copy.words("Hello world")
        self.assertEqual(result, 2)

    def test_seconds(self):
        result = copy.seconds("Hello world")
        self.assertEqual(result, 1)
