import unittest

from tools import json_text


class TestJsonText(unittest.TestCase):
    def test_compact(self):
        result = json_text.compact({"x": 1})
        self.assertEqual(result, '{"x":1}')
