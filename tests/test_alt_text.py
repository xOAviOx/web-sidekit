import unittest

from tools import alt_text


class TestAltText(unittest.TestCase):
    def test_missing(self):
        result = alt_text.missing([{}, {"alt": "cat.jpg"}, {"alt": ""}])
        self.assertEqual(result, [0])

    def test_empty(self):
        result = alt_text.empty([{}, {"alt": "cat.jpg"}, {"alt": ""}])
        self.assertEqual(result, [2])

    def test_filenames(self):
        result = alt_text.filenames([{}, {"alt": "cat.jpg"}, {"alt": ""}])
        self.assertEqual(result, [1])
