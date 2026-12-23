import unittest
from calibration_bins import calibration


class CalibrationTests(unittest.TestCase):
    def test_perfect(self):
        r = calibration([0, 1], [0, 1], bins=2)
        self.assertEqual(r["expected_calibration_error"], 0)
        self.assertEqual(r["brier_score"], 0)

    def test_known(self):
        r = calibration([0, 0, 1, 1], [.1, .4, .7, 1], bins=2)
        self.assertAlmostEqual(r["expected_calibration_error"], .2)
        self.assertAlmostEqual(r["brier_score"], .065)

    def test_empty_bin(self):
        r = calibration([1], [1], bins=4)
        self.assertEqual(r["bins"][-1]["count"], 1)
        self.assertIsNone(r["bins"][0]["observed_rate"])

    def test_boundary(self):
        r = calibration([0, 1], [.5, 1], bins=2)
        self.assertEqual(r["bins"][1]["count"], 2)

    def test_invalid(self):
        for labels, probs, bins in [([1], [-.1], 2), ([2], [.1], 2),
                                     ([1], [1], 0), ([1], [], 2)]:
            with self.subTest(probs=probs), self.assertRaises(ValueError):
                calibration(labels, probs, bins)


if __name__ == "__main__":
    unittest.main()
