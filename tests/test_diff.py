import unittest

from tools import diff


class TestDiff(unittest.TestCase):
    def test_changes(self):
        result = diff.changes(["a\nb", "a\nc"])
        self.assertEqual(
            result, ["--- before", "+++ after", "@@ -1,2 +1,2 @@", " a", "-b", "+c"]
        )

    def test_similarity(self):
        result = diff.similarity(["a\nb", "a\nc"])
        self.assertAlmostEqual(result, 0.5)

    def test_added(self):
        result = diff.added(["a\nb", "a\nc"])
        self.assertEqual(result, ["c"])
