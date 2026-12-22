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


def covariance(fig):
    """Standard fBm covariance at s = 1 for three Hurst exponents."""
    ax = fig.add_axes([0.107, 0.197, 0.85, 0.75])
    t = np.linspace(0, 2, 1001)
    for H, c, y in [(0.2, BLUE, 0.555), (0.5, "black", 1.046), (0.8, RED, 1.50)]:
        k = 0.5 * (1 + t ** (2 * H) - abs(t - 1) ** (2 * H))
        assert np.isclose(k[500], 1) and np.isclose(k[0], 0)
        if H == 0.5:
            np.testing.assert_allclose(k, np.minimum(1, t), atol=1e-14)
        ax.plot(t, k, color=c, lw=3.3, ls="--" if H == 0.5 else "-")
        ax.text(1.59, y, rf"$H={H}$", fontsize=21, color=c)
    ax.scatter([1], [1], color="black", s=50, zorder=4)
    ax.set(
        xlim=(0, 2),
        ylim=(0, 1.67),
        xticks=[0, 0.5, 1, 1.5, 2],
        yticks=[0, 0.5, 1, 1.5],
        xlabel="Time  $t$",
        ylabel=r"$K_H(1,t)$",
    )


def zoom(fig):
    """Rescale the first quarter of each sample path to the unit time interval."""
    for i, (H, c) in enumerate([(0.2, BLUE), (0.8, RED)]):
        path = simulate(H)
        x = np.linspace(0, 1, 129)
        y = 4**H * path[:129]
        ax = fig.add_axes([0.085 + 0.504 * i, 0.2, 0.39, 0.66])
        ax.plot(x, y, lw=2.6, color=c)
        ax.set_title(rf"$H={H}$", fontsize=21, color=c, pad=8)
        ax.set(
            xlim=(0, 1),
            xticks=[0, 0.25, 0.5, 0.75, 1],
            xlabel="Rescaled time  $t$",
            ylabel=r"$4^H B_H(t/4)$",
        )
    lo, hi = np.array([a.get_ylim() for a in fig.axes]).T
    for a in fig.axes:
        a.set_ylim(min(lo), max(hi))


if __name__ == "__main__":
    save(covariance, "SFEfbmplot_covariance")
    save(zoom, "SFEfbmplot_zoom")
