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


def critical():
    """Giraitis et al. (2003), Remark 3.3. Tail of the centred bridge variance."""
    from math import pi

    j = np.arange(1, 51)
    low, high = 0.0, 1.0
    for _ in range(60):
        x = (low + high) / 2
        tail = 2 * np.sum((-1.0) ** (j - 1) * np.exp(-2 * pi * pi * j * j * x))
        if tail > 0.05:
            low = x
        else:
            high = x
    assert round(x, 3) == 0.187
    return x


def vs(z, q):
    """V/S statistic with Bartlett weights 1-j/(q+1) and divisor T."""
    x = z - z.mean()
    n = len(x)
    g = np.array([x[: n - j] @ x[j:] / n for j in range(q + 1)])
    lrv = g[0] + 2 * np.dot(1 - np.arange(1, q + 1) / (q + 1), g[1:])
    s = x.cumsum()
    assert lrv > 0 and abs(s[-1]) < 1e-8
    return s.var() / (n * lrv)


def draw(fig, p):
    r = 100 * np.diff(np.log(p))
    q = np.arange(1, 201)
    ax = fig.add_axes([0.108, 0.215, 0.848, 0.731])
    for x, c, y, label in [(abs(r), RED, 0.48, r"$|r_t|$"), (r, BLUE, 0.045, r"$r_t$")]:
        values = np.array([vs(x, i) for i in q])
        ax.semilogy(q, values, color=c, lw=3.4)
        ax.text(61, y, label, color=c, fontsize=23)
        assert np.isclose(vs(x, 20), vs(3 * x + 2, 20))
        print(label, "V/S at q = 20, 100:", values[[19, 99]])
    ax.axhline(critical(), color="black", lw=1.8, ls="--")
    ax.text(132, 0.23, "5% critical value", fontsize=18)
    ax.set(
        xlim=(1, 200),
        ylim=(0.019, 3),
        xticks=[1, 50, 100, 150, 200],
        xlabel="Newey–West bandwidth  $q$",
        ylabel="V/S",
    )
    ax.set_yticks([0.03, 0.1, 0.3, 1, 3], ["0.03", "0.1", "0.3", "1", "3"])
    ax.minorticks_off()


if __name__ == "__main__":
    _, p = sample(sys.argv[1] if len(sys.argv) > 1 else None)
    fig = plt.figure(figsize=(12.5, 5.25))
    draw(fig, p)
    for ext in (".pdf", ".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
