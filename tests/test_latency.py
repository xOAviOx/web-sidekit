import unittest

from tools import latency


class TestLatency(unittest.TestCase):
    def test_median(self):
        result = latency.median([1, 2, 7, 10])
        self.assertAlmostEqual(result, 4.5)

    def test_p95(self):
        result = latency.p95([1, 2, 7, 10])
        self.assertEqual(result, 10)

    def test_spread(self):
        result = latency.spread([1, 2, 7, 10])
        self.assertAlmostEqual(result, 5.5)
