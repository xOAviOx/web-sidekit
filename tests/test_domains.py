import unittest

from tools import domains


class TestDomains(unittest.TestCase):
    def test_ascii_host(self):
        result = domains.ascii_host("Example.COM")
        self.assertEqual(result, "example.com")
