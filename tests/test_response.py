import unittest

from tools import response


class TestResponse(unittest.TestCase):
    def test_fields(self):
        result = response.fields([{"x": 1, "y": None}, {"x": 2}])
        self.assertEqual(result, ["x", "y"])

    def test_common(self):
        result = response.common([{"x": 1, "y": None}, {"x": 2}])
        self.assertEqual(result, ["x"])

    def test_missing(self):
        result = response.missing([{"x": 1, "y": None}, {"x": 2}])
        self.assertEqual(result, {"x": 0, "y": 1})
