import unittest

from tools import data_uri


class TestDataUri(unittest.TestCase):
    def test_percent(self):
        result = data_uri.percent("Hi")
        self.assertEqual(result, "data:text/plain;charset=utf-8,Hi")
