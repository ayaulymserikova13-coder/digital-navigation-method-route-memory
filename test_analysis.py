import unittest
from itertools import combinations

import numpy as np
import pandas as pd

from src.analysis import compare, exact, habits, hedges, holm, leave_one_out, sensitivity
from src.process_data import read_counts


class AnalysisTests(unittest.TestCase):
    def test_both_inclusive_tails_against_enumeration(self):
        for x, y in [([0, 1, 1], [1, 2, 2]), ([2, 2], [0, 0]),
                     ([1, 1], [1, 1]), ([0, 2], [1, 1])]:
            observed = sum(x)-sum(y)
            tails = np.array([2*sum(s)-sum(x+y) for s in combinations(x+y, len(x))])
            np.testing.assert_allclose(exact(x, y), [(abs(tails) >= abs(observed)).mean(),
                                                     (tails >= observed).mean()])
        with self.assertRaises(ValueError):
            exact([1], [1, 2])

    def test_holm_family_and_monotonicity(self):
        for raw, expected in [([.03, .02], [.04, .04]), ([.01, .1], [.02, .1]),
                              ([.7, .7], [1, 1])]:
            np.testing.assert_allclose(holm(raw), expected)
        with self.assertRaises(ValueError):
            holm([.1, .2, .3])

    def test_single_deletions_and_effect_sign(self):
        x, y = np.array([2, 4, 6]), np.array([1, 1, 4])
        expected = [np.delete(x, i).mean()-y.mean() for i in range(3)]
        expected += [x.mean()-np.delete(y, i).mean() for i in range(3)]
        np.testing.assert_allclose(leave_one_out(x, y), expected)
        self.assertGreater(hedges(x, y), 0)
        self.assertAlmostEqual(hedges(x, y), -hedges(y, x))

    def test_paired_distribution_only(self):
        d = read_counts()
        self.assertAlmostEqual(habits(d)[0], d.TBT.mean()-d.MAP.mean())
        self.assertEqual(habits(d), habits(d[["habit_delta"]]))

    def test_revised_cohort_and_reproducibility(self):
        d = read_counts()
        r = compare(d)
        pd.testing.assert_frame_equal(r, compare(d))
        np.testing.assert_allclose(r.difference_pp, [100*23/175, 12])
        np.testing.assert_allclose(r.p_Holm, [.01605, .00472], atol=.000005)
        np.testing.assert_allclose(r.p_two_sided, 2*r.exploratory_MAP_greater)
        for lower, point, upper in [("low", "difference_pp", "high"),
                                     ("BCa_low", "difference_pp", "BCa_high"),
                                     ("leave_one_out_min", "difference_pp", "leave_one_out_max"),
                                     ("g_low", "g", "g_high")]:
            self.assertTrue(((0 < r[lower]) & (r[lower] < r[point]) & (r[point] < r[upper])).all())

    def test_detectability(self):
        self.assertAlmostEqual(sensitivity(.05), .808707778922, places=10)
        self.assertAlmostEqual(sensitivity(.025), .895612844969, places=10)

    def test_detectability_across_group_sizes(self):
        # Reference values from SciPy 1.14.1 before changing the root parameter.
        for n, d05, d025 in [
            (8, 1.506634227876, 1.697141103095),
            (10, 1.324947392579, 1.484176648414),
            (23, .844728318805, .936061279046),
            (25, .808707778922, .895612844969),
            (37, .660204633953, .729576569222),
        ]:
            for alpha, expected in [(.05, d05), (.025, d025)]:
                with self.subTest(n=n, alpha=alpha):
                    self.assertAlmostEqual(sensitivity(alpha, n), expected, places=10)
