import unittest

from catalog import lookup


class CatalogTests(unittest.TestCase):
    def test_status(self):
        self.assertEqual(lookup("status", "404")[0]["reason"], "Not Found")
        self.assertEqual(lookup("status", "teapot")[0]["code"], 418)
        self.assertFalse(lookup("status", "999"))

    def test_media(self):
        self.assertIn("image/png", [r["media_type"] for r in lookup("mime", ".PNG")])
        self.assertIn(".html", lookup("mime", "text/html")[0]["extensions"])

    def test_legacy(self):
        self.assertEqual(lookup("legacy", "&copy")[0]["canonical"], "&copy;")
        self.assertFalse(lookup("legacy", "&Copy"))
