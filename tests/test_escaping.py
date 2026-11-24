import unittest

from tools import escaping


class TestEscaping(unittest.TestCase):
    def test_content(self):
        result = escaping.content("x<y")
        self.assertEqual(result, "x&lt;y")

    def test_attribute(self):
        result = escaping.attribute("x<y")
        self.assertEqual(result, "x&lt;y")

    def test_component(self):
        result = escaping.component("x<y")
        self.assertEqual(result, "x%3Cy")
