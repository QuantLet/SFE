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


def decay(fig):
    """Impulse weights and autocorrelations of ARFIMA(0,0.3,0)."""
    from math import gamma

    d = 0.3
    k = np.arange(1, 1001)
    weights = np.cumprod((k - 1 + d) / k)
    rho = np.cumprod((k - 1 + d) / (k - d))
    assert np.isclose(
        rho[-1], gamma(1 - d) / gamma(d) * k[-1] ** (2 * d - 1), rtol=1e-6
    )
    assert np.isclose(weights[-1], k[-1] ** (d - 1) / gamma(d), rtol=2e-4)
    ax = fig.add_axes([0.104, 0.198, 0.85, 0.745])
    ax.loglog(k, rho, color=RED, lw=3.5)
    ax.loglog(k, weights, color=BLUE, lw=3.5)
    ax.text(22, 0.185, r"ACF  $\rho(k)$", color=RED, fontsize=22)
    ax.text(17, 0.006, r"Shock response  $b_k$", color=BLUE, fontsize=22)
    ax.set(xlim=(1, 1000), ylim=(0.0015, 0.65), xlabel="Lag  $k$")
    ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    ax.set_yticks(
        [0.002, 0.01, 0.05, 0.2, 0.5], ["0.002", "0.01", "0.05", "0.2", "0.5"]
    )
    ax.minorticks_off()


if __name__ == "__main__":
    save(decay, "SFEarfima_decay")
