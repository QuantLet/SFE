"""Statistics of Financial Markets, sixth edition, Chapter 14. DAX, 2026-12-23."""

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


def memory(fig, r):
    """Compare ACFs of returns and a proxy for volatility on the same scale."""
    ax = fig.add_axes([.1,.23,.87,.71])
    k = np.arange(1,101)
    ax.axhline(0, color="black", lw=1)
    for z, c, label, y in [(r,BLUE,r"$r_t$",-.11),(abs(r),RED,r"$|r_t|$",.26)]:
        u = z-z.mean()
        ac = np.correlate(u,u,"full")[len(u)-1+k]/(u@u)
        np.testing.assert_allclose(ac,[u[:-j]@u[j:]/(u@u) for j in k])
        ax.plot(k,ac,lw=2.7,color=c)
        ax.text(80, y, label, color=c, fontsize=23)
        print(label, ac.min(), ac.max(), ac.mean())
    ax.set(xlabel=r"Lag  $k$  (trading days)", ylabel="Sample ACF",
           xticks=[1,20,40,60,80,100], xlim=(1,100), ylim=(-.14,.36))


if __name__ == "__main__":
    r = 100*np.diff(np.log(sample(sys.argv[1] if len(sys.argv)>1 else None)[1]))
    fig = plt.figure(figsize=(12.5,5.25))
    memory(fig, r)
    for ext in (".pdf",".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
