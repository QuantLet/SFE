"""Statistics of Financial Markets, sixth edition, Chapter 14. Volatility, 2026-12-23."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 18,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)

import csv

ROOT = Path(__file__).resolve().parent


def draw(fig):
    """Table 59. Negative values support positive fractional integration."""
    with (ROOT / "SFErealizedTests_LR.csv").open(newline="") as src:
        rows = list(csv.DictReader(src))
    scores = np.array([float(row["statistic"]) for row in rows])
    assert len(scores) == 4 and np.all(scores < -1.96)
    ax = fig.add_axes([.13, .22, .84, .74])
    ax.axvline(-1.96, color=RED, ls="--", lw=2)
    ax.text(-1.84, 1.5, "−1.96", color=RED, va="center")
    for j, score in enumerate(scores):
        ax.hlines(j, score, 0, color=BLUE, lw=2.5)
        ax.plot(score, j, "o", ms=10, color=BLUE)
        ax.text(score-.16, j, f"{score:.2f}", ha="right", va="center")
    ax.set(xlim=(-9, 0), ylim=(3.5, -.5), xticks=[-8, -6, -4, -2, 0],
           yticks=range(4), yticklabels=[r["ticker"] for r in rows],
           xlabel="Lobato–Robinson statistic")


if __name__ == "__main__":
    fig = plt.figure(figsize=(12.5, 4.17))
    draw(fig)
    for fmt in ["png", "pdf"]:
        fig.savefig(ROOT / f"SFErealizedTests_LR.{fmt}", transparent=True, dpi=180)
    plt.close(fig)
