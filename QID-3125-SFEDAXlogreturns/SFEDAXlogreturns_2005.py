"""Statistics of Financial Markets, sixth edition, Chapter 14. DAX, 2026-12-22."""

from pathlib import Path
from urllib.request import urlopen
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

URL = "https://raw.githubusercontent.com/achl0902-web/back-testing/1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv"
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


def sample(path=None):
    raw = Path(path).read_text() if path else urlopen(URL, timeout=30).read().decode()
    data = np.loadtxt(
        [s for s in raw.splitlines() if "2005-01-03" <= s[:10] <= "2026-12-21"],
        dtype=str,
        delimiter=",",
    )
    dates = data[:, 0].astype("datetime64[D]")
    p = data[:, 1].astype(float)
    assert len(p) == 5580 and np.all(p > 0) and np.all(np.diff(dates).astype(int) > 0)
    return dates, p


def draw(fig, dates, p):
    r = 100 * np.diff(np.log(p))
    assert np.sum(abs(r) > 5) == 43
    years = np.arange(2005, 2027, 3).astype(str)
    ticks = years.astype("datetime64[D]")
    for j in range(2):
        ax = fig.add_axes([0.123, 0.573 - 0.433 * j, 0.854, 0.379])
        if j == 0:
            ax.plot(dates, p, color=BLUE, lw=1.6)
            ax.set(
                ylim=(0, 28500),
                yticks=[5000, 15000, 25000],
                yticklabels=["5,000", "15,000", "25,000"],
                ylabel="DAX",
            )
            ax.set_xticks([])
        else:
            ax.vlines(dates[1:], 0, r, lw=0.76, color=BLUE)
            sel = abs(r) > 5
            ax.vlines(dates[1:][sel], 0, r[sel], color=RED, lw=1.2)
            ax.set(ylim=(-14, 12), yticks=[-10, 0, 10], ylabel=r"$r_t$ (%)")
            ax.set_xticks(ticks, years)
        ax.set_xlim(ticks[0], np.datetime64("2027-01-01"))


if __name__ == "__main__":
    fig = plt.figure(figsize=(12.5, 5.5))
    draw(fig, *sample(sys.argv[1] if len(sys.argv) > 1 else None))
    for ext in (".pdf", ".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
