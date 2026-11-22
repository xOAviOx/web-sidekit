import unittest

from tools import links


class TestLinks(unittest.TestCase):
    def test_absolute(self):
        result = links.absolute(
            {"base": "https://a.test/", "links": ["/x", "//b.test", "#s"]}
        )
        self.assertEqual(
            result, ["https://a.test/x", "https://b.test", "https://a.test/#s"]
        )

    def test_external(self):
        result = links.external(
            {"base": "https://a.test/", "links": ["/x", "//b.test", "#s"]}
        )
        self.assertEqual(result, ["https://b.test"])

    def test_pages(self):
        result = links.pages(
            {"base": "https://a.test/", "links": ["/x", "//b.test", "#s"]}
        )
        self.assertEqual(
            result, ["https://a.test/x", "https://b.test", "https://a.test/"]
        )
