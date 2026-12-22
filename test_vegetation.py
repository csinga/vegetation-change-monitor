import json
from pathlib import Path
import unittest

import vegetation as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_season_and_loss(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["Farm"]["status"], "no threshold crossing")
        self.assertEqual(r["Forest"]["status"], "review sustained decline")
        self.assertEqual(r["Cloud"]["status"], "insufficient pairs")

    def test_invalid(self):
        self.assertIsNone(model.ndvi(0,0))
        with self.assertRaises(ValueError):
            model.ndvi(-1,1)

    def test_duplicate(self):
        self.sample["observations"] *= 2
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
