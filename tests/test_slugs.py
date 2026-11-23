import unittest

from tools import slugs


class TestSlugs(unittest.TestCase):
    def test_words(self):
        result = slugs.words("Hello, WORLD!")
        self.assertEqual(result, ["hello", "world"])
