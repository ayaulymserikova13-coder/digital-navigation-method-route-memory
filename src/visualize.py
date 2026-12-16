"""Revised cohort figures, also runnable as python src/visualize.py."""
from pathlib import Path
from shutil import copyfile

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "figures"
COLORS = {"TBT": "#22558A", "MAP": "#007669"}
INK = "#1A2538"


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    paper = ROOT / "paper" / "figures"
    paper.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=600)
    pdf = OUT / f"{name}.pdf"
    fig.savefig(pdf, metadata={"CreationDate": None})
    if name in ("scores", "navigation_habits", "group_differences"):
        copyfile(pdf, paper / pdf.name)
    plt.close(fig)


def scores(ax, d, field, label):
    for pos, (group, color) in enumerate(COLORS.items()):
        x = d.loc[d.group == group, field + "_pct"].to_numpy()
        for value, n in zip(*np.unique(x, return_counts=True)):
            offsets = (np.arange(n) - (n-1)/2)*.072
            ax.scatter(pos+offsets, np.full(n, value), s=6, color=color, linewidths=0)
        ax.hlines(x.mean(), pos+.32, pos+.47, color=INK, lw=1.3)
    ax.set(xticks=[0, 1], xticklabels=list(COLORS), xlim=(-.53, 1.53),
           ylim=(-2, 105), yticks=range(0, 101, 20), ylabel=label+" (%)")
    ax.grid(axis="y", color="#DFE5EC", lw=.5)


def interval(ax, y, mean, lo, hi, color):
    ax.errorbar(mean, y, xerr=[[mean-lo], [hi-mean]], fmt="D", ms=4,
                capsize=3, color=color, lw=1.4)


@mpl.rc_context({"font.size": 8, "pdf.fonttype": 42, "axes.spines.top": False,
                 "axes.spines.right": False, "axes.axisbelow": True,
                 "axes.spines.left": False, "ytick.major.size": 0,
                 "axes.labelcolor": INK, "axes.edgecolor": "#8294A6"})
def figures(d, r, h):
    panels = [("direction", "Direction", "direction_recall"),
              ("landmark", "Landmark", "landmark_recognition")]
    both, axes = plt.subplots(1, 2, figsize=(3.5, 2.05), layout="constrained")
    for ax, (field, label, name) in zip(axes, panels):
        scores(ax, d, field, label)
        single, panel = plt.subplots(figsize=(3.5, 2.3), layout="constrained")
        scores(panel, d, field, label)
        save(single, name)
    save(both, "scores")

    fig, ax = plt.subplots(figsize=(3.5, 1.25), layout="constrained")
    ax.axvline(0, color=INK, ls="--", lw=.8)
    for y, row in enumerate(r.itertuples()):
        interval(ax, y, row.difference_pp, row.low, row.high, COLORS["MAP"])
    ax.set(yticks=[0, 1], yticklabels=["Directions", "Landmarks"],
           ylim=(1.55, -.55), xlabel="MAP − TBT (percentage points)")
    ax.margins(x=.1)
    save(fig, "group_differences")

    fig, ax = plt.subplots(figsize=(3.5, 1.85), layout="constrained")
    x = np.sort(d.habit_delta.to_numpy())
    ax.axvline(0, color=INK, ls="--", lw=.8)
    ax.scatter(x, np.arange(len(x)), s=2.4, linewidths=0, color=COLORS["TBT"])
    interval(ax, -7, *h, "#C34809")
    ax.set(yticks=[-7], yticklabels=["Mean"], xlabel="TBT − MAP (trips in 30 days)")
    ax.margins(y=.09)
    save(fig, "navigation_habits")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT))
    from src.analysis import compare, habits
    from src.process_data import read_counts

    data = read_counts()
    figures(data, compare(data), habits(data))
