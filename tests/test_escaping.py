import unittest

from tools import escaping


class TestEscaping(unittest.TestCase):
    def test_content(self):
        result = escaping.content("x<y")
        self.assertEqual(result, "x&lt;y")
