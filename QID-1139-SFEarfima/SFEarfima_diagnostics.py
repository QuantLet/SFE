"""Statistics of Financial Markets, sixth edition, Chapter 14. 2026-12-22."""

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

OUT = Path(__file__).resolve().parent
BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 19,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def save(draw, name):
    fig = plt.figure(figsize=(12.5, 5.25))
    draw(fig)
    for ext in ["pdf", "png"]:
        fig.savefig(OUT / f"{name}.{ext}", dpi=180, transparent=True)
    plt.close(fig)


def shift(fig):
    """One deterministic mean shift, identical independent Gaussian errors in both ACFs."""
    n = 1000
    e = np.random.default_rng(20261222).normal(size=n)
    x = e + 2 * (np.arange(n) >= 500)
    corrected = x.copy()
    for block in (corrected[:500], corrected[500:]):
        block -= block.mean()
    assert abs(corrected[:500].mean()) < 1e-12
    a = fig.add_axes([0.077, 0.203, 0.39, 0.69])
    a.plot(np.arange(1, n + 1), x, color=BLUE, lw=1)
    a.step([1, 501, 1000], [0, 2, 2], where="post", color=RED, lw=3.2)
    a.set(xlim=(1, n), xticks=[1, 500, 1000], xlabel="Time  $t$", ylabel=r"$X_t$")
    ax = fig.add_axes([0.584, 0.203, 0.386, 0.69])
    for data, c, label, y in [
        (x, RED, "Full sample", 0.55),
        (corrected, BLUE, "Within regimes", 0.13),
    ]:
        z = data - data.mean()
        ac = np.correlate(z, z, "full")[n - 1 :]
        ax.plot(np.arange(1, 101), ac[1:101] / ac[0], color=c, lw=2.2)
        ax.text(21, y, label, color=c, fontsize=18)
    ax.set(
        xlim=(1, 100),
        ylim=(-0.14, 0.68),
        xticks=[1, 50, 100],
        yticks=[0, 0.25, 0.5],
        xlabel="Lag  $k$",
        ylabel="ACF",
    )


def differences(fig):
    """Compare change variances relative to the one-step change variance."""
    d = 0.4
    k = np.arange(1, 101)
    rho = np.cumprod((k - 1 + d) / (k - d))
    fi = (1 - rho) / (1 - rho[0])
    assert np.isclose(fi[0], 1) and np.all(fi < 1 / (1 - rho[0]))
    ax = fig.add_axes([0.098, 0.21, 0.863, 0.733])
    ax.loglog(k, k, color=RED, lw=3.4)
    ax.loglog(k, fi, color=BLUE, lw=3.4)
    ax.text(5, 22, r"Random walk   $d=1$", fontsize=21, color=RED)
    ax.text(8, 3.3, r"Fractional noise   $d=0.4$", fontsize=21, color=BLUE)
    ax.set(
        xlim=(1, 100), ylim=(0.83, 120), xlabel="Horizon  $k$", ylabel=r"$V(k)/V(1)$"
    )
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_ticks([1, 3, 10, 30, 100], labels=["1", "3", "10", "30", "100"])
    ax.minorticks_off()


if __name__ == "__main__":
    save(shift, "SFEarfima_shift")
    save(differences, "SFEarfima_horizon")
