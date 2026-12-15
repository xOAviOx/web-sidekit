import unittest

from tools import sitemap


class TestSitemap(unittest.TestCase):
    def test_unique(self):
        result = sitemap.unique(["https://a.test", "https://a.test#top"])
        self.assertEqual(result, ["https://a.test"])
