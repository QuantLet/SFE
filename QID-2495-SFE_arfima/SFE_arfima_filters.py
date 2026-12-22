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


def weights(d, n):
    """Coefficients of (1-L)^(-d), including lag zero. Use -d to difference."""
    j = np.arange(1, n + 1)
    return np.r_[1.0, np.cumprod((j - 1 + d) / j)]


def difference(fig):
    j = np.arange(1, 13)
    ax = fig.add_axes([0.108, 0.185, 0.85, 0.77])
    a = weights(-0.4, 12)[1:]
    np.testing.assert_allclose(a[:3], [-0.4, -0.12, -0.064])
    ax.axhline(0, color="black", lw=1)
    ax.vlines(j, 0, a, color=BLUE, lw=3)
    ax.scatter(j, a, color=BLUE, s=55)
    ax.set(
        xlim=(0.5, 12.5),
        ylim=(-0.45, 0.025),
        xticks=j,
        yticks=[-0.4, -0.3, -0.2, -0.1, 0],
        xlabel="Lag  $j$",
        ylabel=r"$a_j$",
    )
    ax.text(3, -0.21, r"$(1-L)^{0.4}=1-0.4L-0.12L^2-0.064L^3-\cdots$", fontsize=23)
    ax.text(3, -0.355, r"$a_0=1,\quad a_j=a_{j-1}\,\frac{j-1-d}{j}$", fontsize=24)


def response(fig):
    j = np.arange(1, 51)
    ax = fig.add_axes([0.098, 0.185, 0.865, 0.77])
    for d, c in [(0.2, BLUE), (0.4, RED)]:
        b = weights(d, 50)
        np.testing.assert_allclose(
            np.convolve(b, weights(-d, 50))[:51], np.r_[1, np.zeros(50)], atol=1e-14
        )
        ax.plot(j, b[1:], color=c, lw=3, marker="o", ms=4)
        ax.text(
            8 if d == 0.2 else 13,
            b[8 if d == 0.2 else 13] + (0.026 if d == 0.4 else 0.018),
            rf"$d={d}$",
            fontsize=21,
            color=c,
        )
    ax.text(14, 0.31, r"$X_t=\sum_{j=0}^{\infty} b_j\,\varepsilon_{t-j}$", fontsize=25)
    ax.text(14, 0.205, r"$b_0=1,\quad b_j=b_{j-1}\,\frac{j-1+d}{j}$", fontsize=23)
    ax.set(
        xlim=(0.5, 50),
        ylim=(-0.01, 0.43),
        xticks=[1, 10, 20, 30, 40, 50],
        yticks=[0, 0.1, 0.2, 0.3, 0.4],
        xlabel="Periods after the shock  $j$",
        ylabel=r"$b_j$",
    )


if __name__ == "__main__":
    save(difference, "SFE_arfima_difference")
    save(response, "SFE_arfima_response")
