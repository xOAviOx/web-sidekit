import unittest

from tools import http_dates


class TestHttpDates(unittest.TestCase):
    def test_header(self):
        result = http_dates.header(0)
        self.assertEqual(result, "Thu, 01 Jan 1970 00:00:00 GMT")

    def test_iso(self):
        result = http_dates.iso(0)
        self.assertEqual(result, "1970-01-01T00:00:00Z")

    def test_millis(self):
        result = http_dates.millis(0)
        self.assertEqual(result, 0)
