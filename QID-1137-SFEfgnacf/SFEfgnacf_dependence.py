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


def dependence(fig):
    """Exact lag correlations of fractional Gaussian noise, excluding lag zero."""
    ax = fig.add_axes([0.102, 0.202, 0.867, 0.753])
    k = np.arange(1, 21)
    for H, c, lab in [(0.2, BLUE, -0.165), (0.5, "black", -0.09), (0.8, RED, 0.322)]:
        rho = 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + (k - 1) ** (2 * H))
        assert np.all(np.sign(rho) == np.sign(H - 0.5))
        ax.vlines(k, 0, rho, color=c, lw=2.5)
        ax.scatter(k, rho, s=36, color=c)
        ax.text(9, lab if H != 0.2 else -0.245, rf"$H={H}$", fontsize=21, color=c)
    ax.set(
        xlim=(0.5, 20.5),
        ylim=(-0.4, 0.59),
        yticks=[-0.3, 0, 0.3, 0.5],
        xticks=[1, 5, 10, 15, 20],
        xlabel="Lag  $k$",
        ylabel=r"$\rho(k)$",
    )


if __name__ == "__main__":
    save(dependence, "SFEfgnacf_dependence")
