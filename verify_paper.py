"""Check the actual IEEE inputs against keyed rows of a fresh public run."""
import hashlib
import re

import numpy as np
import pandas as pd

from src.analysis import B, SEED, sensitivity
from src.process_data import CONFIG, COUNTS, GROUP_SIZE, PROTOCOL, ROOT

PAPER = ROOT / "paper"
RESULTS = ROOT / "results"
ARMS = ("MAP", "TBT")
OUTCOMES = ("direction", "landmark")


def read(path):
    return path.read_text(encoding="utf-8")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contains(text, expected):
    """Require the full claim, including its context, units and order."""
    require(" ".join(expected.split()) in " ".join(text.split()), f"Missing claim: {expected}")


def table_rows(text, label, rows):
    tables = re.findall(r"\\begin{table}.*?\\end{table}", text, re.S)
    [table] = [t for t in tables if r"\label{" + label + "}" in t]
    body = table.split(r"\toprule")[1].split(r"\bottomrule")[0].replace(r"\midrule", "")
    actual = [[cell.strip() for cell in line.split("&")] for line in body.split(r"\\") if line.strip()]
    require(len(actual) == len(rows), f"{label} row count")
    for row, expected in zip(actual, rows):
        require(row == expected, f"{label}: expected {expected}, found {row}")


def pair(a, b):
    return f"[{a:.2f}, {b:.2f}]"


def check_sources(main, sections):
    source = "\n".join([main, *sections])
    bib = read(PAPER / "references.bib")
    keys = re.findall(r"@article\{([^,]+)", bib)
    cited = {k for group in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", source)
             for k in group.split(",")}
    require(set(keys) == cited and len(keys) == len(cited) == 13, "Citation mismatch")
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)", source))
    labels = re.findall(r"\\label\{([^}]+)", source)
    require(refs <= set(labels) and len(labels) == len(set(labels)), "Cross-references")
    figures = re.findall(r"\\includegraphics\[[^]]*\]\{([^}]+)\}", source)
    require(figures == [f"figures/{name}.pdf" for name in
                        ("scores", "group_differences", "navigation_habits")], "Figure order")
    for name in figures:
        require((PAPER / name).read_bytes() == (ROOT / "reports" / name).read_bytes(), name)
    require("instructor-approved" not in source.lower(), "Course wording")


def check_protocol(main, intro, methods, desc):
    n = GROUP_SIZE
    exp = CONFIG["experiment"]
    age = desc.loc[("All", "Age")]
    require([age["min"], age["max"]] == exp["age_years"], "Observed ages")
    for text in [main, methods]:
        contains(text, f"aged {age['min']:.0f}--{age['max']:.0f}")
        contains(text, "up to three minutes")
    contains(main, f"assigned {2*n} adults")
    contains(methods, f"recruited {2*n} volunteers")
    contains(methods, f"assign {n} people to each condition")
    contains(methods, f"approximately {exp['approximate_distance_m']}~m")
    contains(methods, f"Both groups used {exp['app']}")
    contains(methods, rf"\binom{{{2*n}}}{{{n}}}")
    contains(methods, f"{B:,} bootstrap samples")
    contains(methods, f"resampling seed {SEED}")
    contains(methods, r"$1/3$ and $1/2$")
    contains(methods, r"D_i=100\frac{c_{i,D}}{7},\qquad L_i=100\frac{c_{i,L}}{12}")
    contains(methods, r"\overline{Y}_{\mathrm{MAP}}-\overline{Y}_{\mathrm{TBT}}")
    require([PROTOCOL[k] for k in ("map_study_max_minutes", "test_delay_minutes",
            "direction_decision_points", "straight_decisions", "landmark_photos_total",
            "encountered_landmarks", "new_landmarks", "habit_window_days")] ==
            [3, 2, 7, 1, 12, 6, 6, 30], "Protocol changed. Review the manuscript.")
    require(intro.index("{RQ2}") < intro.index("{RQ3}") < intro.index("{RQ1}"), "RQ order")
    contains(intro, "previous 30 days")
    rows = [["Measure", *[f"{a} ($n={n}$)" for a in ARMS]]]
    for title, field in [("Age (years)", "Age"), ("Digital map experience (1--5)", "Exp"),
                         ("TBT trips in 30 days", "TBT"), ("Prior map study trips in 30 days", "MAP")]:
        cells = [title]
        for arm in ARMS:
            row = desc.loc[(arm, field)]
            require(row.n == n, f"{arm} {field} count")
            cells.append(f"{row['mean']:.2f} ({row.sd:.2f})")
        rows.append(cells)
    table_rows(methods, "tab:protocol", rows)


def check_memory(main, results, conclusion, r, rec, mde):
    d, l = [r.loc[name] for name in OUTCOMES]
    contains(main, f"higher by {d.difference_pp:.2f} percentage points on direction recall "
             f"and {l.difference_pp:.2f} on landmark recognition")
    rows = [["Measure", "Directions", "Landmarks"]]
    for arm in ARMS:
        require((r[arm + "_n"] == GROUP_SIZE).all(), arm + " count")
        rows.append([rf"{arm} \% (SD), $n={GROUP_SIZE}$",
                     *[f"{x[arm+'_pct']:.2f} ({x[arm+'_sd']:.2f})" for x in (d, l)]])
    for name, cell in [
        ("Difference (pp)", lambda x: f"{x.difference_pp:.2f}"),
        (r"95\% CI (pp)", lambda x: pair(x.low, x.high)),
        ("Hedges' $g$", lambda x: f"{x.g:.2f}"),
        (r"95\% CI for $g$", lambda x: pair(x.g_low, x.g_high)),
        ("Exact $p$", lambda x: f"{x.p_two_sided:.5f}"),
        ("Holm $p$", lambda x: f"{x.p_Holm:.5f}"),
    ]:
        rows.append([name, cell(d), cell(l)])
    table_rows(results, "tab:results", rows)
    contains(results, f"All {2*GROUP_SIZE} participants")
    for row, verb, noun, phrase in [(d, "recalled", "decisions", "a mean advantage of"),
                                    (l, "classified", "photographs correctly", "equivalent to")]:
        gain = (row.MAP_correct-row.TBT_correct)/GROUP_SIZE
        contains(results, f"{verb} {row.MAP_correct:.0f} of {row.trials_per_group:.0f} {noun} "
                 f"versus {row.TBT_correct:.0f} for TBT, {phrase} {gain:.2f}")
    contains(results, f"upper-tail probabilities were {d.exploratory_MAP_greater:.5f} "
             f"and {l.exploratory_MAP_greater:.5f}, respectively")
    a, b = rec.loc["MAP"], rec.loc["TBT"]
    for label, field, denominator, rate in [
        ("For MAP and TBT respectively, hit counts", "hits", "targets", "hit_pct"),
        ("False alarms", "false_alarms", "foils", "FA_pct")
    ]:
        require(a[denominator] == b[denominator], denominator)
        contains(results, f"{label} were {a[field]:.0f} and {b[field]:.0f} of {a[denominator]:.0f} "
                 rf"({a[rate]:.2f}\% and {b[rate]:.2f}\%)")
    contains(results, f"{a.hits-b.hits:.0f} of the {l.MAP_correct-l.TBT_correct:.0f} additional "
             f"correct classifications came from hits and {b.false_alarms-a.false_alarms:.0f} "
             "from correct rejections")
    contains(results, f"Perfect scores (MAP, TBT) were {a.max_D_n:.0f} and {b.max_D_n:.0f} for "
             f"directions and {a.max_L_n:.0f} and {b.max_L_n:.0f} for landmarks")
    contains(results, f"individual accuracy by {100*GROUP_SIZE/d.trials_per_group:.2f} or "
             f"{100*GROUP_SIZE/l.trials_per_group:.2f} pp")
    contains(results, f"BCa intervals were {pair(d.BCa_low, d.BCa_high)} pp for directions "
             f"and {pair(l.BCa_low, l.BCa_high)} pp for landmarks")
    contains(results, f"ranges of {d.leave_one_out_min:.2f}--{d.leave_one_out_max:.2f} and "
             f"{l.leave_one_out_min:.2f}--{l.leave_one_out_max:.2f} pp")
    contains(results, f"as our {l.difference_pp:.2f} pp contrast")
    require((mde.power == .8).all(), "Planning power")
    contains(results, rf"with {GROUP_SIZE} per arm, 80\% power requires Cohen's $d$ of "
             rf"{mde.loc[.05, 'Cohen_d']:.3f} at $\alpha=0.05$ or "
             rf"{mde.loc[.025, 'Cohen_d']:.3f} at the first Holm threshold of 0.025")
    sizes = []
    for row in (d, l):
        effect = row.difference_pp / np.sqrt((row.MAP_sd**2 + row.TBT_sd**2)/2)
        sizes.append(next(n for n in range(8, 500) if sensitivity(.025, n) <= effect))
    contains(conclusion, rf"80\% power and $\alpha=0.025$ suggests {sizes[0]} participants "
             f"per arm for directions and {sizes[1]} for landmarks")


def check_habits(results, desc, h):
    t, m, delta = [desc.loc[("All", field)] for field in ("TBT", "MAP", "habit_delta")]

    def quartiles(x):
        return f"{x['median']:g} [{x.Q1:g}, {x.Q3:g}]"

    contains(results, f"mean of {t['mean']:.2f} TBT trips and {m['mean']:.2f} map-study trips")
    contains(results, f"Medians [first, third quartiles] were {quartiles(t)} and {quartiles(m)}")
    contains(results, rf"mean paired difference was {h.mean_delta:.2f} trips (95\% CI "
             f"{pair(h.low, h.high)}, BCa {pair(h.BCa_low, h.BCa_high)})")
    contains(results, f"The median was {quartiles(delta)}")
    contains(results, f"Of {delta.n:.0f} differences, {h.positive:.0f} were positive, "
             f"{h.tied:.0f} zero and {h.negative:.0f} negative")
    contains(results, f"Single deletions gave means of {h.leave_one_out_min:.2f}--{h.leave_one_out_max:.2f}")


def main():
    source = read(PAPER / "main.tex")
    sections = [read(PAPER / (name + ".tex")) for name in re.findall(r"\\input\{([^}]+)\}", source)]
    intro, methods, results, conclusion = sections
    log = read(RESULTS / "run.txt")
    contains(log, f"{COUNTS.name} SHA256 {hashlib.sha256(COUNTS.read_bytes()).hexdigest()}")
    contains(log, f"seed={SEED}, draws={B}")
    for package in ("Python", "numpy", "scipy"):
        [version] = re.findall(rf"^{package} (\S+)$", log, re.M)
        contains(methods, f"{dict(numpy='NumPy', scipy='SciPy').get(package, package)} {version}")

    def table(name, keys):
        return pd.read_csv(RESULTS / f"{name}.csv").set_index(keys, verify_integrity=True)

    desc = table("descriptives", ["group", "field"])
    check_sources(source, sections)
    check_protocol(source, intro, methods, desc)
    check_memory(source, results, conclusion, table("comparisons", "outcome"),
                 table("recognition", "group"), table("sensitivity", "alpha"))
    [habits] = pd.read_csv(RESULTS / "habits.csv").itertuples(index=False)
    check_habits(results, desc, habits)
    print("Checked protocol, abstract, both tables, results, planning, citations and figure copies.")


if __name__ == "__main__":
    main()
