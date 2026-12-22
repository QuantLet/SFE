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


def simulate(H):
    """Match the 512 increments and common normal draws of SFEfbmplot_scaling.py."""
    n = 512
    z = np.random.default_rng(20261222).standard_normal(n)
    k = np.arange(n)
    rho = 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + abs(k - 1) ** (2 * H))
    C = rho[abs(k[:, None] - k)]
    L = np.linalg.cholesky(C)
    np.testing.assert_allclose(L @ L.T, C, atol=1e-12)
    path = np.r_[0, np.cumsum(L @ z) / n**H]
    np.testing.assert_allclose(n**H * np.diff(path), L @ z, atol=1e-12)
    return path


def corr(H, k):
    return 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + (k - 1) ** (2 * H))


def tail(fig):
    """Absolute correlations on logarithmic axes, excluding lag zero."""
    ax = fig.add_axes([0.113, 0.207, 0.847, 0.746])
    k = np.arange(1, 1001)
    for H, c, y in [(0.2, BLUE, 0.000012), (0.8, RED, 0.21)]:
        rho = corr(H, k)
        assert np.all(np.sign(rho) == np.sign(H - 0.5))
        assert np.isclose(rho[-1], H * (2 * H - 1) * k[-1] ** (2 * H - 2), rtol=1e-5)
        ax.loglog(k, abs(rho), color=c, lw=3.4)
        ax.text(4 if H < 0.5 else 22, y, rf"$H={H}$     slope $\to {2*H-2:.1f}$", color=c, fontsize=21)
    ax.set(xlim=(1, 1000), ylim=(1e-6, 1), xlabel="Lag  $k$", ylabel=r"$|\rho(k)|$")
    ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    ax.set_yticks([1e-6, 1e-4, 0.01, 1])
    ax.minorticks_off()


def comparison(fig):
    """Sample ACF and population ACF for the simulated paths used on slides 17 and 22."""
    k = np.arange(1, 31)
    for j, (H, c) in enumerate([(0.2, BLUE), (0.8, RED)]):
        y = 512**H * np.diff(simulate(H))
        z = y - y.mean()
        ac = np.correlate(z, z, "full")[len(z) - 1 :]
        ac = ac[1:31] / ac[0]
        np.testing.assert_allclose(ac, [z[:-i] @ z[i:] / (z @ z) for i in k])
        ax = fig.add_axes([0.088 + 0.501 * j, 0.208, 0.382, 0.658])
        ax.axhline(0, color="black", lw=0.8)
        ax.vlines(k, 0, ac, color=c, lw=3)
        ax.plot(k, corr(H, k), color="black", lw=2.2, marker="o", ms=3)
        ax.set(
            xlim=(0, 31),
            ylim=(-0.45, 0.61),
            xticks=[1, 10, 20, 30],
            yticks=[-0.3, 0, 0.3, 0.5],
            xlabel="Lag  $k$",
            ylabel="ACF",
        )
        ax.set_title(rf"$H={H}$", fontsize=21, pad=7, color=c)


if __name__ == "__main__":
    save(tail, "SFEfgnacf_tail")
    save(comparison, "SFEfgnacf_sample")
