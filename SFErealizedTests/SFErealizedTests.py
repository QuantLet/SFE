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


def read_tests():
    # Reported in Long Memory, Figures 85 and 86. No tick observations are inferred.
    with (ROOT / "SFErealizedTests.csv").open(newline="") as src:
        rows = list(csv.DictReader(src))
    assert [r["ticker"] for r in rows] == ["GOOG", "JNJ", "AIG", "GS"]
    for row in rows:
        for test in ("ADF", "KPSS"):
            value = float(row[test])
            critical = float(row[test+"_1pct"])
            reject = value < critical if test == "ADF" else value > critical
            print(row["ticker"], test, value, critical, reject)
            assert reject
    return rows


def samples(fig, rows):
    ax = fig.add_axes([.25, .20, .71, .76])
    ax.set(xlim=(1989, 2014), ylim=(-.55, 1.62), yticks=[0, 1],
           yticklabels=["Daily closes", "Transactions"], xticks=[1990, 1995, 2000, 2005, 2010, 2013])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0, pad=12)
    for y, start, end, label, colour in [
        (0, 1990, 2012+5/12, "DAX, S&P 500, BASF, Walmart", BLUE),
        (1, 2006, 2010, ", ".join(r["ticker"] for r in rows), RED)]:
        ax.plot([start, end], [y, y], color=colour, lw=5, solid_capstyle="butt")
        ax.plot([start, end], [y, y], "|", color=colour, ms=17, mew=2)
        ax.text((start+end)/2, y+.18, label, ha="center", va="bottom", fontsize=18)


def tests(fig, rows):
    for j, (test, title, low, high, ticks) in enumerate([
        ("ADF", "ADF    Unit root", -14, 0, [-14, -10, -6, -2, 0]),
        ("KPSS", "KPSS    Trend stationarity", 0, 4, range(5))]):
        ax = fig.add_axes([.12+.48*j, .22, .375, .61])
        critical = float(rows[0][test+"_1pct"])
        ax.axvline(critical, color=RED, ls="--", lw=2)
        ax.text(critical, 1.01, f"{critical:.2f}", color=RED, ha="center",
                va="bottom", transform=ax.get_xaxis_transform(), fontsize=16)
        for i, row in enumerate(rows):
            x = float(row[test])
            ax.plot(x, i, "o", color=BLUE, ms=12)
            ax.text(x+.041*(high-low), i, f"{x:.2f}", va="center", fontsize=17)
        ax.set(ylim=(1.6, -.6), yticks=[0, 1], yticklabels=[r["ticker"] for r in rows],
               xlim=(low, high), xticks=ticks)
        ax.set_xlabel(title, labelpad=6)


if __name__ == "__main__":
    rows = read_tests()
    for name, draw, data in [("samples", samples, rows), ("GOOG_JNJ", tests, rows[:2]),
                             ("AIG_GS", tests, rows[2:])]:
        fig = plt.figure(figsize=(12.5, 4.17))
        draw(fig, data)
        for ext in ["pdf", "png"]:
            fig.savefig(ROOT / f"SFErealizedTests_{name}.{ext}", transparent=True, dpi=180)
        plt.close(fig)
