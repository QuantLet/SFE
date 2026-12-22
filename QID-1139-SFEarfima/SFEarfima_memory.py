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


def fractional_acf(d, k):
    """Exact ARFIMA(0,d,0) ACF for integer lags starting at one."""
    return np.cumprod((k - 1 + d) / (k - d))


def memory(fig):
    k = np.arange(1, 1001)
    ax = fig.add_axes([0.112, 0.185, 0.845, 0.77])
    for d, c in [(0.2, BLUE), (0.4, RED)]:
        rho = fractional_acf(d, k)
        assert np.isclose(rho[0], d / (1 - d))
        ax.loglog(k, rho, lw=3.5, color=c)
        ax.text(
            29,
            rho[28] * 1.3,
            rf"$d={d}$     slope $\to {2*d-1:.1f}$",
            color=c,
            fontsize=21,
        )
    ax.set(xlim=(1, 1000), ylim=(0.002, 1.15), ylabel=r"$\rho(k)$", xlabel="Lag  $k$")
    ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    ax.set_yticks(
        [0.003, 0.01, 0.03, 0.1, 0.3, 1], ["0.003", "0.01", "0.03", "0.1", "0.3", "1"]
    )
    ax.minorticks_off()


def spectrum(fig):
    """Unit innovation variance. The pole itself is excluded."""
    x = np.geomspace(0.001, 1, 1000)
    ax = fig.add_axes([0.108, 0.185, 0.85, 0.77])
    for d, c in [(0.2, BLUE), (0.4, RED)]:
        f = (2 * np.sin(np.pi * x / 2)) ** (-2 * d) / (2 * np.pi)
        ax.loglog(x, f, lw=3.5, color=c)
        ix = 150 if d == 0.4 else 100
        ax.text(
            x[ix],
            f[ix] * (1.28 if d == 0.4 else 0.48),
            rf"$d={d}$",
            color=c,
            fontsize=22,
        )
        assert np.all(np.diff(f) < 0)
    ax.text(
        0.028, 7, r"$f(\lambda)=\frac{1}{2\pi}\,|2\sin(\lambda/2)|^{-2d}$", fontsize=25
    )
    ax.set(
        xlim=(0.001, 1),
        ylim=(0.065, 21),
        ylabel=r"$f(\lambda)$",
        xlabel=r"Frequency  $\lambda/\pi$",
    )
    ax.set_xticks([0.001, 0.01, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
    ax.set_yticks([0.1, 0.3, 1, 3, 10], ["0.1", "0.3", "1", "3", "10"])
    ax.minorticks_off()


if __name__ == "__main__":
    save(memory, "SFEarfima_acf")
    save(spectrum, "SFEarfima_spectrum")
