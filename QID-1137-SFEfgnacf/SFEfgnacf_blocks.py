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


def blocks(fig):
    """Variance of a block mean of unit variance fractional Gaussian noise."""
    ax = fig.add_axes([0.118, 0.202, 0.845, 0.748])
    m = 2 ** np.arange(7)
    for H, c, label in [(0.2, BLUE, 0.003), (0.5, "black", 0.152), (0.8, RED, 0.60)]:
        d = H - 0.5
        v = m ** (2 * d - 1)
        for size, var in zip(m, v):
            k = np.arange(1, size)
            rho = 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + (k - 1) ** (2 * H))
            assert np.isclose(var, (size + 2 * np.dot(size - k, rho)) / size**2)
        ax.loglog(m, v, color=c, lw=3, marker="o", ms=6, ls="--" if H == 0.5 else "-")
        ax.text(8, label, rf"$H={H},\quad d={d:.1f}$", color=c, fontsize=20)
    ax.set(
        xlim=(0.95, 68),
        ylim=(0.0008, 1.45),
        xlabel="Block length  $m$",
        ylabel=r"$\mathrm{Var}(\overline{Y}_m)$",
    )
    ax.set_xticks(m, [str(j) for j in m])
    ax.set_yticks([0.001, 0.01, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
    ax.minorticks_off()


def increments(fig):
    """Recover unit variance fGn from the same unit-interval paths as slide 17."""
    for i, (H, c) in enumerate([(0.2, BLUE), (0.8, RED)]):
        y = 512**H * np.diff(simulate(H))[:128]
        ax = fig.add_axes([0.08 + 0.504 * i, 0.2, 0.392, 0.66])
        ax.axhline(0, color="black", lw=0.8)
        ax.plot(np.arange(1, 129), y, color=c, lw=1.95)
        ax.set_title(rf"$H={H}$", fontsize=21, pad=7, color=c)
        assert abs(y).max() < 4
        ax.set(
            xlim=(1, 128),
            ylim=(-4, 4),
            xticks=[1, 32, 64, 96, 128],
            yticks=[-3, 0, 3],
            xlabel="Step  $k$",
            ylabel=r"$Y_k$",
        )


if __name__ == "__main__":
    save(blocks, "SFEfgnacf_blocks")
    save(increments, "SFEfgnacf_increments")
