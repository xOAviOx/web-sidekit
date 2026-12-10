import unittest

from tools import response


class TestResponse(unittest.TestCase):
    def test_fields(self):
        result = response.fields([{"x": 1, "y": None}, {"x": 2}])
        self.assertEqual(result, ["x", "y"])
