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


def regimes(fig):
    """Unit impulse responses of fractional filters, including nonstationary cases."""
    ax = fig.add_axes([0.104, 0.193, 0.86, 0.748])
    k = np.arange(1, 101)
    for d, c, ls, y in [
        (1, RED, "-", 1.045),
        (0.7, RED, "--", 0.385),
        (0.3, BLUE, "-", 0.115),
        (0, "black", ":", -0.115),
        (-0.3, BLUE, "--", -0.29),
    ]:
        b = np.cumprod((k - 1 + d) / k)
        assert np.isclose(b[0], d)
        if d == 1:
            assert np.all(b == 1)
        if d == 0:
            assert np.all(b == 0)
        ax.semilogx(k, b, color=c, lw=3, linestyle=ls)
        ax.text(30 if d >= 0 else 1.65, y, rf"$d={d}$", color=c, fontsize=21)
    ax.set(
        xlim=(1, 100),
        ylim=(-0.36, 1.19),
        xlabel="Periods after the shock  $k$",
        ylabel=r"$b_k$",
        yticks=[-0.3, 0, 0.3, 0.7, 1],
    )
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100], ["1", "2", "5", "10", "20", "50", "100"])
    ax.minorticks_off()


if __name__ == "__main__":
    save(regimes, "SFE_arfima_regimes")
