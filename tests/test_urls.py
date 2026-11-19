import unittest

from tools import urls


class TestUrls(unittest.TestCase):
    def test_parts(self):
        result = urls.parts("https://EXAMPLE.com:8080/a?b=c#d")
        self.assertEqual(
            result,
            {
                "scheme": "https",
                "netloc": "EXAMPLE.com:8080",
                "path": "/a",
                "query": "b=c",
                "fragment": "d",
            },
        )

    def test_host(self):
        result = urls.host("https://EXAMPLE.com:8080/a?b=c#d")
        self.assertEqual(result, "example.com")

    def test_defrag(self):
        result = urls.defrag("https://EXAMPLE.com:8080/a?b=c#d")
        self.assertEqual(result, "https://EXAMPLE.com:8080/a?b=c")

    def test_tracking(self):
        result = urls.tracking("https://x.test/p?gclid=1&a=2#f")
        self.assertEqual(result, ["gclid"])

    def test_clean(self):
        result = urls.clean("https://x.test/p?gclid=1&a=2#f")
        self.assertEqual(result, "https://x.test/p?a=2#f")

    def test_segments(self):
        result = urls.segments("https://x.test/p?gclid=1&a=2#f")
        self.assertEqual(result, ["p"])
