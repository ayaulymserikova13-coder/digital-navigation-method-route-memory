"""Reproduce the revised cohort from the public frequency table."""
import hashlib
import platform
from importlib.metadata import version

import pandas as pd

from src.visualize import figures
from src.analysis import B, SEED, compare, habit_checks, sensitivity, summaries
from src.process_data import COUNTS, ROOT, read_counts

OUT = ROOT / "results"


def main():
    d = read_counts()
    comparisons = compare(d)
    habits = habit_checks(d)
    descriptions, recognition = summaries(d)
    mde = pd.DataFrame([dict(alpha=a, power=.8, Cohen_d=sensitivity(a))
                        for a in (.05, .025)])
    OUT.mkdir(exist_ok=True)
    tables = dict(comparisons=comparisons, descriptives=descriptions,
                  recognition=recognition, habits=habits, sensitivity=mde)
    for name, table in tables.items():
        table.to_csv(OUT / f"{name}.csv", index=False, float_format="%.12g", lineterminator="\n")

    figures(d, comparisons, habits.loc[0, ["mean_delta", "low", "high"]].to_numpy())
    lines = [f"Python {platform.python_version()}"]
    lines.extend(f"{p} {version(p)}" for p in
                 ["numpy", "pandas", "scipy", "openpyxl", "matplotlib", "PyYAML"])
    lines.extend([
        f"{COUNTS.name} SHA256 {hashlib.sha256(COUNTS.read_bytes()).hexdigest()}",
        f"N={len(d)}, groups={d.group.value_counts().to_dict()}, seed={SEED}, draws={B}",
        "Sorted within arms. PCG64: direction MAP/TBT then landmark MAP/TBT.",
        "Pooled habit_delta: MAP then TBT, fresh PCG64. SciPy BCa resets RandomState per estimate.",
        "Marginal 95% percentile intervals. Exact balanced assignment, Holm across both outcomes.",
    ])
    for name, table in tables.items():
        lines.extend([name, table.to_string(index=False)])
    log = "\n".join(lines)
    (OUT / "run.txt").write_text(log + "\n", encoding="utf-8")
    print(log)


if __name__ == "__main__":
    main()
