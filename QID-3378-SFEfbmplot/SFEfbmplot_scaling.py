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


def scaling(fig):
    """Marginal laws of standard fractional Brownian motion, H = 0.8."""
    H = 0.8
    for i in [0, 1]:
        ax = fig.add_axes([0.088 + i * 0.51, 0.20, 0.385, 0.666])
        for t, c in [(4, RED), (1, BLUE)]:
            sd = t**H if i == 0 else 1
            x = np.linspace(-9, 9, 1801)
            y = np.exp(-0.5 * (x / sd) ** 2) / (np.sqrt(2 * np.pi) * sd)
            ax.plot(
                x, y, color=c, lw=4 if t == 4 else 3, ls="--" if i and t == 1 else "-"
            )
            if i == 1 and t == 4:
                reference = y
            if i == 1:
                np.testing.assert_allclose(reference, y)
        ax.set(
            xlim=(-8, 8),
            ylim=(0, 0.46),
            yticks=[0, 0.2, 0.4],
            xticks=[-8, -4, 0, 4, 8],
            xlabel=[r"$B_H(t)$", r"$B_H(t)/t^H$"][i],
        )
        ax.set_title(["Original scale", "Rescaled"][i], fontsize=21, pad=7)
        if not i:
            ax.set_ylabel("Density")
            ax.text(1.45, 0.31, r"$t=1$", color=BLUE, fontsize=21)
            ax.text(3, 0.13, r"$t=4$", color=RED, fontsize=21)
        else:
            ax.text(2.2, 0.30, r"$t=1$", color=BLUE, fontsize=21)
            ax.text(2.2, 0.22, r"$t=4$", color=RED, fontsize=21)


def paths(fig):
    """Sample exact Gaussian increments by Cholesky factorization, using common innovations."""
    n = 512
    z = np.random.default_rng(20261222).standard_normal(n)
    t = np.linspace(0, 1, n + 1)
    for i, (H, c) in enumerate([(0.2, BLUE), (0.8, RED)]):
        k = np.arange(n)
        acf = 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + abs(k - 1) ** (2 * H))
        C = acf[abs(k[:, None] - k)]
        L = np.linalg.cholesky(C)
        np.testing.assert_allclose(L @ L.T, C, atol=1e-12)
        assert np.isclose(C.sum(), n ** (2 * H))
        path = np.r_[0, np.cumsum(L @ z) / n**H]
        ax = fig.add_axes([0.091 + i * 0.505, 0.198, 0.381, 0.665])
        ax.plot(t, path, color=c, lw=2.3)
        ax.set(xlim=(0, 1), xticks=[0, 0.5, 1], xlabel="Time  $t$", ylabel=r"$B_H(t)$")
        ax.set(ylim=(-3.15, 1), yticks=[-3, -2, -1, 0, 1])
        ax.set_title(rf"$H={H}$", fontsize=21, color=c, pad=8)


if __name__ == "__main__":
    save(scaling, "SFEfbmplot_scaling")
    save(paths, "SFEfbmplot_paths")
