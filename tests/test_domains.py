import unittest

from tools import domains


class TestDomains(unittest.TestCase):
    def test_ascii_host(self):
        result = domains.ascii_host("Example.COM")
        self.assertEqual(result, "example.com")

    def test_unicode_host(self):
        result = domains.unicode_host("Example.COM")
        self.assertEqual(result, "example.com")

    def test_labels(self):
        result = domains.labels("Example.COM")
        self.assertEqual(result, ["com", "example"])
