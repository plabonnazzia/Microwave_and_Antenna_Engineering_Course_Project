"""Synthetic unit-test values only; not antenna simulation results."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tools"))
from analyze_s11 import load_csv, metrics
from build_projects import patch_dimensions


class AnalysisTests(unittest.TestCase):
    def test_threshold_crossings(self):
        result = metrics([(0.8, -5), (0.9, -15), (1.0, -5)])
        self.assertAlmostEqual(result['bands'][0]['low_ghz'], 0.85)
        self.assertAlmostEqual(result['bands'][0]['high_ghz'], 0.95)
        self.assertAlmostEqual(result['bands'][0]['bandwidth_mhz'], 100)
        self.assertFalse(result['bands'][0]['range_limited'])

    def test_no_band(self):
        self.assertEqual(metrics([(0.9, -0.33), (1.1, -0.34)])['bands'], [])

    def test_clipped_band(self):
        result = metrics([(0.8, -15), (0.9, -20), (1.0, -15)])
        self.assertTrue(result['bands'][0]['range_limited'])

    def test_separate_bands(self):
        result = metrics([(0.8, -5), (0.9, -15), (1.0, -5), (1.1, -15), (1.2, -5)])
        self.assertEqual(len(result['bands']), 2)

    def test_invalid_order_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            f = Path(temp)/'test.csv'
            f.write_text('frequency_ghz,s11_db\n1,-5\n0.9,-10\n')
            with self.assertRaises(ValueError):
                load_csv(f)

    def test_positive_db_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            f = Path(temp)/'test.csv'
            f.write_text('frequency_ghz,s11_db\n0.9,10\n1,20\n')
            with self.assertRaises(ValueError):
                load_csv(f)

    def test_dimensions(self):
        w, length, effective = patch_dimensions()
        self.assertTrue(100 < w < 103)
        self.assertTrue(78 < length < 81)
        self.assertTrue(1 < effective < 4.4)


if __name__ == '__main__':
    unittest.main()
