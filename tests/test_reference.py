import html.entities
import unittest

from reference import find, records


class ReferenceTests(unittest.TestCase):
    def test_html_aliases(self):
        aliases = {}
        for row in records():
            self.assertEqual(row["points"], [f"U+{ord(c):04X}" for c in row["text"]])
            for alias in row["entities"]:
                self.assertNotIn(alias, aliases)
                aliases[alias] = row["text"]
        self.assertEqual(
            aliases,
            {"&" + k: v for k, v in html.entities.html5.items() if k.endswith(";")},
        )

    def test_queries(self):
        self.assertEqual(list(find("&copy;")), list(find("©")))
        self.assertEqual(next(find("U+00a9"))["text"], "©")
        self.assertEqual(next(find("&Aacute;"))["text"], "Á")
        self.assertEqual(next(find("&aacute;"))["text"], "á")
        self.assertTrue(list(find("double arrow")))
