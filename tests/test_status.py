import unittest

from tools import status


class TestStatus(unittest.TestCase):
    def test_classes(self):
        result = status.classes([201, 301, 403, 503])
        self.assertEqual(result, {"2xx": 1, "3xx": 1, "4xx": 1, "5xx": 1})

    def test_errors(self):
        result = status.errors([201, 301, 403, 503])
        self.assertAlmostEqual(result, 0.5)

    def test_redirects(self):
        result = status.redirects([201, 301, 403, 503])
        self.assertEqual(result, [1])
