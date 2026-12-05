import unittest

from tools import latency


class TestLatency(unittest.TestCase):
    def test_median(self):
        result = latency.median([1, 2, 7, 10])
        self.assertAlmostEqual(result, 4.5)
