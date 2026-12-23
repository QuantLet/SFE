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


def estimate(z, m):
    """Profile out C and solve the first-order condition by bisection."""
    n = len(z)
    lam = 2*np.pi*np.arange(1, m+1)/n
    x = np.log(lam)
    I = abs(np.fft.rfft(z-z.mean())[1:m+1])**2/(2*np.pi*n)
    u = x-x.mean()

    def slope(d):
        return u @ (I*np.exp(2*d*u))

    lo, hi = -1., 1.
    assert slope(lo) < 0 < slope(hi)
    for _ in range(60):
        d = (lo+hi)/2
        if slope(d) < 0:
            lo = d
        else:
            hi = d
    C = np.mean(I*lam**(2*d))

    def objective(t):
        return np.log(np.mean(I*lam**(2*t))) - 2*t*x.mean()

    assert objective(d) < min(objective(d-1e-5), objective(d+1e-5))
    return lam, I, d, C, objective


def spectrum(fig, r):
    lam, I, d, C, _ = estimate(abs(r), 74)
    ax = fig.add_axes([.1,.24,.87,.71])
    ax.loglog(lam, I, "o", ms=6, color=BLUE, alpha=.72)
    ax.loglog(lam, C*lam**(-2*d), lw=3.4, color=RED)
    ax.set(xlabel=r"Frequency  $\lambda_j$", ylabel=r"$I_j$", xlim=(.001,.09),
           xticks=[.001,.002,.005,.01,.02,.05,.08],
           xticklabels=["0.001","0.002","0.005","0.01","0.02","0.05","0.08"],
           yticks=[.01,.1,1,10], yticklabels=["0.01","0.1","1","10"], ylim=(.007,22))
    ax.minorticks_off()


def profile(fig, r):
    ax = fig.add_axes([.11,.23,.85,.71])
    grid = np.linspace(-.32,.495,300)
    for z, c, label, x in [(r, BLUE, r"$r_t$", -.29), (abs(r), RED, r"$|r_t|$", .28)]:
        _, _, d, _, Q = estimate(z, 74)
        print(label, d)
        ax.plot(grid, [Q(t)-Q(d) for t in grid], lw=3.4, color=c)
        ax.plot(d, 0, "o", ms=11, color=c)
        ax.text(x, .135, label+rf"   $\widehat{{d}}={d:.3f}$", color=c, fontsize=21)
    ax.set(xlabel=r"Memory parameter  $d$", ylabel=r"$Q_m(d)-Q_m(\widehat{d})$",
           xlim=(-.32,.495), ylim=(-.04,.56), yticks=[0,.2,.4])


def bandwidth(fig, r):
    """Pointwise normal reference intervals, ignoring possible spectral bias."""
    m = np.array([74,92,142,176,993])
    ax = fig.add_axes([.1,.23,.86,.72])
    for z, c, offset, label in [(r, BLUE, -.09, r"$r_t$"), (abs(r), RED, .09, r"$|r_t|$")]:
        d = np.array([estimate(z, count)[2] for count in m])
        print(label, d)
        ax.errorbar(np.arange(5)+offset, d, yerr=.98/np.sqrt(m), fmt="o", ms=9,
                    lw=3, capsize=6, capthick=2, color=c)
        ax.text(4.32, d[-1] if c == RED else -.09, label, va="center", color=c, fontsize=23)
    ax.axhline(0, color="black", lw=1, ls="--")
    ax.set(xlim=(-.5,4.8),ylim=(-.28,.65), xticks=range(5), xticklabels=m,
           xlabel=r"Number of frequencies  $m$", ylabel=r"$\widehat{d}$")


if __name__ == "__main__":
    r = 100*np.diff(np.log(sample(sys.argv[1] if len(sys.argv)>1 else None)[1]))
    for draw in (spectrum, profile, bandwidth):
        fig = plt.figure(figsize=(12.5,5.25))
        draw(fig, r)
        for ext in (".pdf",".png"):
            fig.savefig(Path(__file__).with_name("SFEPer_LW_"+draw.__name__+ext),
                        transparent=True, dpi=180)
        plt.close(fig)
