import unittest

from tools import diff


class TestDiff(unittest.TestCase):
    def test_changes(self):
        result = diff.changes(["a\nb", "a\nc"])
        self.assertEqual(
            result, ["--- before", "+++ after", "@@ -1,2 +1,2 @@", " a", "-b", "+c"]
        )
