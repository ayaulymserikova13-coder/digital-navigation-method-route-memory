"""Check revised source values against the last run, without compiling the paper."""
import re

import numpy as np
import pandas as pd

from src.analysis import sensitivity
from src.process_data import ROOT

paper = ROOT / "paper"
source = (paper / "main.tex").read_text(encoding="utf8")
for section in sorted((paper / "sections").glob("*.tex")):
    source += section.read_text(encoding="utf8")
bib = (paper / "references.bib").read_text(encoding="utf8")
keys = set(re.findall(r"@article\{([^,]+)", bib))
cited = {k for group in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", source)
         for k in group.split(",")}
assert keys == cited and len(keys) == 13
assert set(re.findall(r"\\(?:eq)?ref\{([^}]+)", source)) <= set(re.findall(r"\\label\{([^}]+)", source))
for name in re.findall(r"\\includegraphics\[[^]]*\]\{([^}]+)\}", source):
    assert (paper / name).read_bytes() == (ROOT / "reports" / name).read_bytes()


def check(fragment):
    assert fragment in source, fragment


def table(name):
    return pd.read_csv(ROOT / "results" / (name + ".csv"))


def pair(a, b):
    return f"[{a:.2f}, {b:.2f}]"


r = table("comparisons")
for row in r.itertuples():
    check(f"{row.MAP_correct} of {row.trials_per_group}")
    check(f"{row.TBT_correct} for TBT")
    for group in ("MAP", "TBT"):
        check(f"{getattr(row, group+'_pct'):.2f} ({getattr(row, group+'_sd'):.2f})")
    check(pair(row.low, row.high))
    check(pair(row.g_low, row.g_high))
    check(pair(row.BCa_low, row.BCa_high))
    check(f"{row.leave_one_out_min:.2f}--{row.leave_one_out_max:.2f}")
    for p in [row.p_two_sided, row.p_Holm, row.exploratory_MAP_greater]:
        check(f"{p:.5f}")
    d = row.difference_pp / np.sqrt((row.MAP_sd**2 + row.TBT_sd**2)/2)
    n = next(n for n in range(8, 500) if sensitivity(.025, n) <= d)
    print(row.outcome, "planning d", round(d, 4), "per arm", n)
    check(f"{n} participants per arm" if row.outcome == "direction" else f"{n} for landmarks")
for field in ("difference_pp", "g"):
    check(" & ".join(f"{v:.2f}" for v in r[field]))
for d in table("sensitivity").Cohen_d:
    check(f"{d:.3f}")
for row in table("recognition").iloc[1:].itertuples():
    for rate in [row.hit_pct, row.FA_pct]:
        check(f"{rate:.2f}\\%")
h = table("habits").iloc[0]
check(pair(h.low, h.high))
check(pair(h.BCa_low, h.BCa_high))
check(f"{h.mean_delta:.2f} trips")
for row in table("descriptives").itertuples():
    if row.group != "All" and row.field in ("Age", "Exp", "TBT", "MAP"):
        check(f"{row.mean:.2f} ({row.sd:.2f})")
    if row.group == "All" and row.field in ("MAP", "TBT", "habit_delta"):
        check(f"{row.median:g} [{row.Q1:g}, {row.Q3:g}]")
print("Source fragments, citations, labels and figure copies checked.")
