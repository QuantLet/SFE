"""Statistics of Financial Markets, sixth edition, Chapter 14. DAX, 2026-12-22."""

from pathlib import Path
from urllib.request import urlopen
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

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


def experiment(prices):
    """Compare the dispersion of nonoverlapping block averages with a permutation baseline."""
    x = abs(100 * np.diff(np.log(prices)))
    m = 2 ** np.arange(7)

    def curve(z):
        return np.array(
            [z[: len(z) // k * k].reshape(-1, k).mean(1).var(ddof=1) for k in m]
        )

    v = curve(x)
    rng = np.random.default_rng(20261222)
    shuffled = np.array([curve(rng.permutation(x)) for _ in range(500)])
    np.testing.assert_allclose(shuffled[:, 0], v[0])
    return m, v, np.median(shuffled, axis=0)


def draw(fig, p):
    m, v, baseline = experiment(p)
    ax = fig.add_axes([0.119, 0.2, 0.835, 0.738])
    for y, c in [(v, RED), (baseline, BLUE)]:
        ax.loglog(m, y / y[0], color=c, lw=3.3, marker="o", ms=7)
    ax.text(8, 0.46, "Absolute DAX returns", color=RED, fontsize=20)
    ax.text(3, 0.042, "Shuffled returns", color=BLUE, fontsize=20)
    ax.set(
        xlim=(0.93, 69),
        ylim=(0.009, 1.3),
        xlabel="Block length  $m$  (trading days)",
        ylabel="Relative variance",
    )
    ax.set_xticks(m, [str(j) for j in m])
    ax.set_yticks([0.01, 0.03, 0.1, 0.3, 1], ["0.01", "0.03", "0.1", "0.3", "1"])
    ax.minorticks_off()


if __name__ == "__main__":
    _, p = sample(sys.argv[1] if len(sys.argv) > 1 else None)
    m, v, b = experiment(p)
    for name, y in [("Observed", v), ("Median of 500 permutations", b)]:
        slope = np.polyfit(np.log(m), np.log(y), 1)[0]
        print(
            name,
            "H from a log-log slope (descriptive only):",
            1 + slope / 2,
            "relative variance at 64:",
            y[-1] / y[0],
        )
    fig = plt.figure(figsize=(12.5, 5.25))
    draw(fig, p)
    for ext in (".pdf", ".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
