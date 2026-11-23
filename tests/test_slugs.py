import unittest

from tools import slugs


class TestSlugs(unittest.TestCase):
    def test_words(self):
        result = slugs.words("Hello, WORLD!")
        self.assertEqual(result, ["hello", "world"])

    def test_slug(self):
        result = slugs.slug("Hello, WORLD!")
        self.assertEqual(result, "hello-world")

    def test_path(self):
        result = slugs.path("Hello, WORLD!")
        self.assertEqual(result, "/hello-world")
