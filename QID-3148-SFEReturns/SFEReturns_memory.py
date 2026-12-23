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
NAMES = ["DAX", "S&P 500", "BASF", "Walmart"]
FIGURES = ["indices", "stocks", "acf_indices", "acf_stocks", "LB", "GSP", "GPH", "VS", "LR", "summary"]


def read_data():
    """Digitized ranges and correlations are for display only. Tests are transcribed."""
    def load(stem):
        return np.loadtxt(ROOT / f"SFEReturns_{stem}.csv", delimiter=",", skiprows=1)
    ranges = load("ranges")[:, 1:].reshape(100, 4, 2)
    assert np.all(ranges[:, :, 0] <= ranges[:, :, 1])
    acf = load("squared_acf")[:, 1:]
    assert acf.shape == (81, 4) and np.all(acf[0] == 1) and np.all(abs(acf) <= 1)
    with (ROOT / "SFEReturns_diagnostics.csv").open(newline="") as src:
        rows = list(csv.reader(src))[1:]
    tables = {}
    for method in ["ADF", "KPSS", "LB", "GSP", "GPH", "VS", "LR"]:
        selected = [r for r in rows if r[1] == method]
        labels = [r[2] for r in selected]
        data = np.array([[float(x.rstrip("*")) if x else np.nan for x in r[3:]] for r in selected])
        stars = np.array([[x.endswith("**") for x in r[3:]] for r in selected])
        tables[method] = labels, data, stars
    assert np.all(tables["ADF"][1][0, :4] < -2.57)
    assert np.all(tables["KPSS"][1][0, :4] < .21)
    # Negative raw-return entries in Table 63 cannot be variance ratios.
    assert np.all(tables["VS"][1][:, :4] < 0)
    np.testing.assert_array_equal((tables["VS"][1][:, 4:] > .1869).sum(1), [4, 3, 1, 0])
    for method in ["GSP", "GPH"]:
        assert tables[method][2][:, 4:].all()
    return ranges, acf, tables


def pair(fig, data, start, squared):
    ranges, acf, tables = data
    for j in range(2):
        i = j+start
        ax = fig.add_axes([.067+.495*j, .235, .412, .69])
        if squared:
            x = np.arange(1, 81)
            y = acf[1:, i]
            ax.vlines(x, 0, y, color=BLUE, lw=1.5)
            ax.plot(x, y, "o", ms=3.8, color=BLUE)
            ax.axhline(1.96/np.sqrt(5883), color=RED, ls="--", lw=1.6)
            ax.set(ylim=(0, .45), xlim=(0, 81), xticks=[0, 20, 40, 60, 80],
                   yticks=[0, .2, .4], xlabel="Lag (trading days)")
        else:
            lo, hi = ranges[:, i].T
            ax.vlines(np.arange(100)+.5, lo, hi, color=BLUE, lw=2.2)
            ax.axhline(0, color="black", lw=.65)
            ax.set(xlim=(0, 100), ylim=(-15, 15), yticks=[-10, 0, 10],
                   xticks=[0, 100], xticklabels=["1990", "2012"])
            adf, kpss = [tables[m][1][0, i] for m in ("ADF", "KPSS")]
            ax.text(.5, -.235, f"ADF  {adf:.0f}       KPSS  {kpss:.2f}", ha="center",
                    va="center", transform=ax.transAxes, fontsize=17)
        ax.tick_params(labelsize=16)
        ax.text(.5, 1.02, NAMES[i], va="bottom", ha="center", color=BLUE,
                transform=ax.transAxes, fontsize=18)


def table(fig, tables, method):
    labels, data, stars = tables[method]
    vs = method == "VS"
    if vs:
        data = data[:, 4:]
    if method == "GPH":
        labels = ["T^{0.5}", "T^{0.6}", "T^{0.8}"]
    n, cols = data.shape
    ax = fig.add_axes([.006, .015, .986, .97])
    ax.set(xlim=(0, 1), ylim=(-.55, n+1.6))
    ax.axis("off")
    dx = .88/cols
    for j in range(cols):
        x = .12+dx*(j+.5)
        ax.text(x, n+.15, NAMES[j%4], color=BLUE, va="center", ha="center", fontsize=16)
        for k, val in enumerate(data[:, j]):
            highlight = bool(stars[k, j])
            if vs:
                highlight = val > .1869
            if method == "LB":
                highlight = val >= .05
            ax.text(x, n-1-k, f"{val:.2f}", ha="center", va="center",
                    color=RED if highlight else "black", fontsize=18)
    ax.text(.06, n+.15, "$q$" if method in ("VS", "LB") else "$m$",
            va="center", ha="center", color=BLUE, fontsize=18)
    for k, lab in enumerate(labels):
        ax.text(.06, n-1-k, f"$"+lab+"$", ha="center", va="center", fontsize=18)
    ax.axhline(n-.35, lw=1, color=BLUE)
    if not vs:
        ax.text(.34, n+1.05, r"Returns  $r_t$", ha="center", va="center", fontsize=19)
        ax.axvline(.56, ymax=.97, color=BLUE, lw=.8)
    ax.text(.56 if vs else .78, n+1.05, r"Squared returns  $r_t^2$",
            ha="center", va="center", fontsize=19)


def comparison(fig, tables, summary):
    data = tables["GSP" if summary else "LR"][1]
    ax = fig.add_axes([.16, .225, .81, .73])
    if summary:
        ax.axvline(0, ls="--", lw=1, color="black")
    else:
        for c in (-1.96, 1.96):
            ax.axvline(c, ls="--", color="black", lw=1)
    for j, colour in enumerate([BLUE, RED]):
        for i in range(4):
            x = data[:, i+4*j]
            y = i+(.11 if j else -.11)
            if summary:
                ax.hlines(y, min(x), max(x), color=colour, lw=3)
                ax.plot(x, [y]*len(x), "o", color=colour, ms=9)
            else:
                ax.plot(x[0], y, "o", color=colour, ms=10)
                ax.text(x[0]+(-1.3 if j else 1.3), y, f"{x[0]:.0f}" if j else f"{x[0]:.2f}",
                        va="center", ha="right" if j else "left", fontsize=16, color=colour)
    ax.set(ylim=(3.55, -.55), yticks=range(4), yticklabels=NAMES,
           xlim=(-.13, .65) if summary else (-50, 14),
           xlabel="Local Whittle estimates at three bandwidths" if summary else "Lobato–Robinson statistic")
    ax.text(.37 if summary else .36, .90, r"$r_t$", transform=ax.transAxes, color=BLUE, fontsize=20)
    ax.text(.47 if summary else .46, .90, r"$r_t^2$", transform=ax.transAxes, color=RED, fontsize=20)


def draw(fig, data, number):
    if number < 68:
        pair(fig, data, 2*(number % 2), number >= 66)
    elif number < 72:
        table(fig, data[2], FIGURES[number-64])
    else:
        comparison(fig, data[2], number == 73)


if __name__ == "__main__":
    data = read_data()
    for i, name in enumerate(FIGURES, 64):
        fig = plt.figure(figsize=(12.5, 4.17))
        draw(fig, data, i)
        for fmt in ["png", "pdf"]:
            fig.savefig(ROOT / f"SFEReturns_{name}.{fmt}", transparent=True, dpi=180)
        plt.close(fig)
