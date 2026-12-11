import unittest

from tools import json_text


class TestJsonText(unittest.TestCase):
    def test_compact(self):
        result = json_text.compact({"x": 1})
        self.assertEqual(result, '{"x":1}')

    def test_stable(self):
        result = json_text.stable({"x": 1})
        self.assertEqual(result, '{\n  "x": 1\n}')

    def test_saving(self):
        result = json_text.saving({"x": 1})
        self.assertEqual(result, 5)
