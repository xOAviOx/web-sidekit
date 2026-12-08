import unittest

from tools import http_dates


class TestHttpDates(unittest.TestCase):
    def test_header(self):
        result = http_dates.header(0)
        self.assertEqual(result, "Thu, 01 Jan 1970 00:00:00 GMT")
