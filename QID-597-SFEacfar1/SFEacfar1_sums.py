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


def partial_sums(fig):
    """Compare two valid ACFs with identical first lag. Exclude lag zero."""
    k = np.arange(1, 201)
    phi = 2 ** (-0.4)
    ar = np.cumsum(phi**k)
    power = np.cumsum((1.0 + k) ** (-0.4))
    np.testing.assert_allclose(ar, phi * (1 - phi**k) / (1 - phi))
    assert np.isclose(ar[0], power[0])
    ax = fig.add_axes([0.096, 0.18, 0.875, 0.77])
    ax.plot(k, power, lw=3.5, color=RED)
    ax.plot(k, ar, lw=3.5, color=BLUE)
    ax.set(
        xlim=(0, 200),
        ylim=(0, 42),
        xticks=[1, 50, 100, 150, 200],
        yticks=[0, 10, 20, 30, 40],
        xlabel="Maximum lag  $K$",
        ylabel=r"$S_K$",
    )
    ax.text(22, 31, r"$S_K=\sum_{k=1}^{K}|\rho(k)|$", fontsize=25)
    ax.text(125, 37, r"Power law   $(1+k)^{-0.4}$", color=RED, fontsize=20)
    ax.text(86, 6.2, r"AR(1)   $\phi=2^{-0.4}$", color=BLUE, fontsize=20)


if __name__ == "__main__":
    save(partial_sums, "SFEacfar1_sums")
