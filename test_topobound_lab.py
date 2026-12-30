"""Tests for topobound_lab (arXiv:2612.46826 abstract audit)."""

import unittest
from fractions import Fraction

import topobound_lab as tb


class TestPrintedNumber(unittest.TestCase):
    def test_gain_fraction(self):
        self.assertEqual(tb.MAX_GAIN, Fraction(359, 1000))
        self.assertEqual(tb.MAX_GAIN_PP, Fraction(359, 10))

    def test_max_baseline(self):
        # 100 - 35.9 = 64.1%
        self.assertEqual(tb.max_baseline_at_max_gain(), Fraction(641, 1000))

    def test_final_range(self):
        lo, hi = tb.final_accuracy_range()
        self.assertEqual(lo, Fraction(359, 1000))
        self.assertEqual(hi, Fraction(1))

    def test_rounding_interval(self):
        lo, hi = tb.rounding_interval_pp()
        self.assertEqual(lo, Fraction(717, 20))   # 35.85
        self.assertEqual(hi, Fraction(719, 20))   # 35.95


class TestBaselineDependence(unittest.TestCase):
    def test_relative_gain_low_baseline(self):
        # 10% -> 45.9% is 4.59x
        self.assertEqual(tb.relative_gain(Fraction(1, 10)), Fraction(459, 100))

    def test_relative_gain_high_baseline(self):
        # 60% -> 95.9%
        self.assertEqual(tb.relative_gain(Fraction(3, 5)), Fraction(959, 600))

    def test_error_cut_half_baseline(self):
        # baseline 50%: removes 35.9/50 = 71.8% of errors
        self.assertEqual(tb.error_cut_share(Fraction(1, 2)), Fraction(359, 500))

    def test_error_cut_at_max_baseline(self):
        # baseline 64.1%: gain reaches 100%, all errors removed
        self.assertEqual(
            tb.error_cut_share(tb.max_baseline_at_max_gain()), Fraction(1))

    def test_error_cut_low_baseline(self):
        # baseline 10%: removes 359/900 ~ 39.9% of errors
        self.assertEqual(tb.error_cut_share(Fraction(1, 10)), Fraction(359, 900))


class TestCountsAndUncertainty(unittest.TestCase):
    def test_exact_denominator(self):
        self.assertEqual(tb.exact_count_denominator(), 1000)

    def test_se_shrinks_with_n(self):
        self.assertGreater(tb.diff_standard_error_pp(100),
                           tb.diff_standard_error_pp(1000))

    def test_se_values(self):
        self.assertAlmostEqual(tb.diff_standard_error_pp(100), 7.071, places=3)
        self.assertAlmostEqual(tb.diff_standard_error_pp(1000), 2.236, places=3)


class TestAttributionAndUpTo(unittest.TestCase):
    def test_equal_split(self):
        self.assertEqual(tb.equal_split_gain_pp(3), Fraction(359, 30))

    def test_up_to_mean(self):
        # 4 benchmarks, one at max, rest +5pp: mean 12.725pp
        self.assertEqual(tb.up_to_compatible_mean(4, Fraction(5)),
                         Fraction(509, 40))

    def test_up_to_mean_zero_rest(self):
        self.assertEqual(tb.up_to_compatible_mean(5, Fraction(0)),
                         Fraction(359, 50))


class TestOutcomeBottleneckToy(unittest.TestCase):
    def test_route_success(self):
        # q=0.95, L=20 -> ~35.85% of routes fully correct
        self.assertAlmostEqual(
            float(tb.route_success(Fraction(95, 100), 20)), 0.3585, places=4)

    def test_route_success_short(self):
        self.assertEqual(tb.route_success(Fraction(9, 10), 2), Fraction(81, 100))

    def test_process_signals(self):
        self.assertEqual(tb.process_signals_per_route(20), 20)


if __name__ == "__main__":
    unittest.main()
