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
T = 1003
NAMES = ["GOOG", "JNJ", "AIG", "GS"]
LAGS = np.array([5, 25, 50])
CRITICAL = 0.1869


def read_data():
    """Figures 87–88 are digitized ACF points. Tables 56–58 are reported values."""
    raw = np.loadtxt(ROOT / "SFErealizedTests_acf.csv", delimiter=",", skiprows=1)
    np.testing.assert_array_equal(raw[:, 0], np.arange(81))
    acf = raw[:, 1:]
    assert acf.shape == (81, 4) and np.all(acf[0] == 1) and np.all(abs(acf) <= 1)
    with (ROOT / "SFErealizedTests_memory.csv").open(newline="") as src:
        rows = list(csv.DictReader(src))
    tables = {}
    for method, size in [("GSP", 3), ("GPH", 3), ("VS", 4)]:
        subset = [r for r in rows if r["method"] == method]
        values = np.array([[float(r[k]) for k in NAMES] for r in subset])
        assert values.shape == (size, 4)
        tables[method] = ([r["bandwidth"] for r in subset], values)
    np.testing.assert_array_equal((tables["VS"][1] > CRITICAL).sum(axis=1), [4, 4, 4, 0])
    return acf, tables


def ljung_box(acf):
    """Approximate Q from digitized correlations, without a fitted-model adjustment."""
    lag = np.arange(1, len(acf))[:, None]
    q = T*(T+2)*np.cumsum(acf[1:]**2 / (T-lag), axis=0)
    assert np.all(np.diff(q, axis=0) >= 0)
    return q[LAGS-1]


def correlograms(fig, acf, start):
    q = ljung_box(acf)
    bound = 1.96 / np.sqrt(T)
    for j in range(2):
        i = start+j
        ax = fig.add_axes([.063+.497*j, .25, .418, .69])
        x = np.arange(1, 81)
        ax.axhline(0, color="black", lw=.8)
        ax.axhline(bound, color=RED, lw=1.6, ls="--")
        ax.axhline(-bound, color=RED, lw=1.6, ls="--")
        ax.vlines(x, 0, acf[1:, i], color=BLUE, lw=1.25)
        ax.plot(x, acf[1:, i], "o", ms=3.7, color=BLUE)
        ax.set(xlim=(0, 81), ylim=(-.09, .94), xticks=[0, 20, 40, 60, 80],
               yticks=[0, .4, .8])
        ax.tick_params(labelsize=16)
        ax.text(.98, .95, NAMES[i], transform=ax.transAxes, ha="right", va="top",
                color=BLUE, fontsize=20)
        ax.set_xticklabels(["0", "20", "40", "60", "80"])
        ax.text(.98, .74, "Lag (days)", transform=ax.transAxes, ha="right", fontsize=15)
        label = "     ".join(rf"$Q_{{{k}}}\approx {round(val, -2):.0f}$" for k, val in zip(LAGS, q[:, i]))
        ax.text(.5, -.31, label, transform=ax.transAxes,
                fontsize=16, ha="center", va="center")


def memory(fig, table, method):
    labels, values = table
    if method == "GPH":
        labels = ["T^{0.5}", "T^{0.6}", "T^{0.8}"]
    for i, ticker in enumerate(NAMES):
        ax = fig.add_axes([.061+i*.246, .19, .192, .76])
        x = np.arange(3)
        ax.set(xlim=(-.38, 2.38), ylim=(.30, .98 if method == "GSP" else 1.65),
               xticks=x, xticklabels=["$"+s+"$" for s in labels])
        ax.tick_params(labelsize=15)
        ax.set_yticks([.5, .8] if method == "GSP" else [.5, 1, 1.5])
        if i:
            ax.set_yticklabels([])
        ax.text(.5, .99, ticker, color=BLUE, transform=ax.transAxes,
                ha="center", va="top", fontsize=18)
        ax.axhline(.5, color=RED, ls="--", lw=1.5)
        ax.plot(x, values[:, i], "o-", color=BLUE, ms=8, lw=2.4)
        for k, val in enumerate(values[:, i]):
            below = val <= .52 or (i == 0 and k == 1 and method == "GPH")
            ax.annotate(f"{val:.2f}", (k, val), xytext=(-22 if (i == 0 and k == 1 and method == "GPH") else 0, -10 if below else 8),
                        textcoords="offset points", ha="center",
                        va="top" if below else "bottom", fontsize=15)


def rescaled(fig, table):
    labels, values = table
    ax = fig.add_axes([.015, .015, .97, .97])
    ax.set(xlim=(0, 5), ylim=(-.6, 4.65))
    ax.axis("off")
    for j, name in enumerate([r"$q$"] + NAMES):
        ax.text(.5+j, 4.12, name, color=BLUE, fontsize=20, ha="center", va="center")
    ax.axhline(3.62, color=BLUE, lw=1.2)
    for i, label in enumerate(labels):
        ax.text(.5, 3-i, label, fontsize=20, ha="center", va="center")
        for j, val in enumerate(values[i]):
            ax.text(1.5+j, 3-i, f"{val:.2f}", fontsize=21, ha="center", va="center",
                    color=RED if val <= CRITICAL else "black")


def draw(fig, data, index):
    acf, tables = data
    if index < 2:
        correlograms(fig, acf, 2*index)
    elif index < 4:
        method = ["GSP", "GPH"][index-2]
        memory(fig, tables[method], method)
    else:
        rescaled(fig, tables["VS"])


if __name__ == "__main__":
    data = read_data()
    print("Approximate Ljung–Box Q at lags 5, 25 and 50", NAMES)
    print(ljung_box(data[0]).round())
    for i, name in enumerate(["acf_GOOG_JNJ", "acf_AIG_GS", "GSP", "GPH", "VS"]):
        fig = plt.figure(figsize=(12.5, 4.17))
        draw(fig, data, i)
        for fmt in ["png", "pdf"]:
            fig.savefig(ROOT / f"SFErealizedTests_{name}.{fmt}", transparent=True, dpi=180)
        plt.close(fig)
