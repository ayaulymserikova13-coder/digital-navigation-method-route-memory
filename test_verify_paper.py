"""Regression tests for mislabelled estimates that still contain every number."""
import unittest

from verify_paper import table_rows


class ManuscriptTableTests(unittest.TestCase):
    def test_swaps_are_detected(self):
        text = r"""
        \begin{table}\label{tab:test}\toprule
        Measure & Direction & Landmark\\\midrule
        MAP \% & 70 & 80\\
        TBT \% & 50 & 60\\\bottomrule
        \end{table}"""
        expected = [["Measure", "Direction", "Landmark"],
                    [r"MAP \%", "70", "80"], [r"TBT \%", "50", "60"]]
        table_rows(text, "tab:test", expected)
        for before, after in [
            ("70 & 80", "80 & 70"),
            ("Direction & Landmark", "Landmark & Direction"),
            (r"MAP \%", "MAP pp"),
            ("TBT", "MAP"),
        ]:
            with self.subTest(before=before), self.assertRaises(ValueError):
                table_rows(text.replace(before, after), "tab:test", expected)
