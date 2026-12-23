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


def spectrum(z):
    n = len(z)
    lam = 2*np.pi*np.arange(1, n//2 + 1)/n
    I = abs(np.fft.rfft(z-z.mean())[1:])**2 / (2*np.pi*n)
    np.testing.assert_allclose(4*np.pi*I.sum()/n, z.var())  # odd sample size
    return lam, I


def test(fig, r):
    """Signed Lobato–Robinson statistic. A pole gives a negative score."""
    m = int(np.sqrt(len(r)))
    u = np.log(np.arange(1, m+1))
    ax = fig.add_axes([.09, .224, .87, .70])
    ax.axhline(0, color="black", lw=1)
    for x in (-1.96, 1.96):
        ax.axvline(x, ymin=.36, color="black", ls="--", lw=1.5)
    ax.text(0, .35, "Central 95%", ha="center")
    for z, c, name in [(r, BLUE, r"$r_t$"), (abs(r), RED, r"$|r_t|$")]:
        I = spectrum(z)[1][:m]
        s = np.sqrt(m)*((u-u.mean()) @ I)/I.sum()
        ax.plot(s, 0, "o", ms=14, color=c)
        ax.text(s, -.34, name + f"    {s:.2f}", ha="center", color=c, fontsize=22)
        print(name, m, s)
    ax.set(xlim=(-9.5, 4), ylim=(-.6, .68), yticks=[], xticks=[-8, -6, -4, -1.96, 0, 1.96, 4],
           xticklabels=["−8", "−6", "−4", "−1.96", "0", "1.96", "4"], xlabel=r"Lobato–Robinson statistic  $t_m$")
    ax.spines["left"].set_visible(False)


def fit(z, m, trim=0):
    lam, I = spectrum(z)
    x = np.log(4*np.sin(lam[trim:m]/2)**2)
    y = np.log(I[trim:m])
    xc = x-x.mean()
    d = -xc @ (y-y.mean()) / (xc @ xc)
    a = y.mean() + d*x.mean()
    np.testing.assert_allclose([-d, a], np.polyfit(x, y, 1), atol=1e-10)
    return x, y, d, a


def regression(fig, r):
    m = int(np.sqrt(len(r)))
    for i, (z, c, label) in enumerate([(r, BLUE, r"$r_t$"), (abs(r), RED, r"$|r_t|$")]):
        ax = fig.add_axes([.09 + .478*i, .215, .39, .64])
        x, y, d, a = fit(z, m)
        ax.scatter(x, y, s=30, color=c, alpha=.72, edgecolors="none")
        ax.plot(x, a-d*x, color=c, lw=3.4)
        print(d, y.min(), y.max())
        ax.set(xlabel=r"$X_j$", xlim=(-14, -4.5), ylim=(-7, 3), yticks=[-6,-4,-2,0,2])
        if i == 0:
            ax.set_ylabel(r"$\log I_j$")
        ax.set_title(label + rf"      $\widehat{{d}}={d:.3f}$", color=c, fontsize=21, pad=8)


def bandwidth(fig, r):
    alpha = [.50, .525, .575, .60, .80]
    m = [int(len(r)**a) for a in alpha]
    ax = fig.add_axes([.1, .225, .86, .73])
    for trim, c, lab in [(0, RED, "All frequencies up to $m$"), (5, BLUE, "First five omitted")]:
        ds = [fit(abs(r), k, trim)[2] for k in m]
        print(trim, m, ds)
        ax.plot(range(5), ds, "o-", color=c, ms=9, lw=3)
        ax.text(.05 if trim else .42, .62 if trim else .397, lab, color=c, fontsize=19)
    ax.set(xticks=range(5), xticklabels=m, xlabel=r"Upper frequency index  $m$",
           ylabel=r"$\widehat{d}$", ylim=(.27,.69), yticks=[.3,.4,.5,.6])


if __name__ == "__main__":
    _, p = sample(sys.argv[1] if len(sys.argv) > 1 else None)
    r = 100 * np.diff(np.log(p))
    for draw in (test, regression, bandwidth):
        fig = plt.figure(figsize=(12.5, 5.25))
        draw(fig, r)
        for ext in (".pdf", ".png"):
            fig.savefig(Path(__file__).with_name("SFEPer_" + draw.__name__ + ext),
                        transparent=True, dpi=180)
        plt.close(fig)
