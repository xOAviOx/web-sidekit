"""Regression checks for the offline example library."""

import json
import unittest
from pathlib import Path

from run import commands


class ExampleTests(unittest.TestCase):
    def compare(self, actual, expected):
        if isinstance(expected, float):
            self.assertAlmostEqual(
                actual, expected, delta=max(1e-10, abs(expected) * 1e-10)
            )
        elif isinstance(expected, list):
            self.assertIsInstance(actual, list)
            self.assertEqual(len(actual), len(expected))
            for a, b in zip(actual, expected):
                self.compare(a, b)
        elif isinstance(expected, dict):
            self.assertEqual(actual.keys(), expected.keys())
            for k, v in expected.items():
                self.compare(actual[k], v)
        else:
            self.assertEqual(actual, expected)

    def test_examples(self):
        for path in sorted(
            (Path(__file__).resolve().parents[1] / "examples").glob("*.json")
        ):
            actions = commands(path.stem)
            for name, case in json.loads(path.read_text(encoding="utf-8")).items():
                for action, expected in case["output"].items():
                    with self.subTest(project=path.stem, case=name, action=action):
                        result = actions[action](case["input"])
                        self.compare(result, expected)
