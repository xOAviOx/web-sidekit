import unittest

from tools import data_uri


class TestDataUri(unittest.TestCase):
    def test_percent(self):
        result = data_uri.percent("Hi")
        self.assertEqual(result, "data:text/plain;charset=utf-8,Hi")

    def test_encoded(self):
        result = data_uri.encoded("Hi")
        self.assertEqual(result, "data:text/plain;charset=utf-8;base64,SGk=")

    def test_shortest(self):
        result = data_uri.shortest("Hi")
        self.assertEqual(result, "data:text/plain;charset=utf-8,Hi")
