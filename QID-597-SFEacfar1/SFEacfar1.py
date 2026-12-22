"""Statistics of Financial Markets, sixth edition, Chapter 14 (2026-12-22)."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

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


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(
            OUT / f"{name}.{ext}",
            dpi=180,
            transparent=True,
            metadata={"Creator": "QuantLet"},
        )
    plt.close(fig)


def decay_plot(fig, box):
    k = np.arange(1, 101)
    phi = 2.0 ** (-0.4)
    ax = fig.add_axes(box)
    ax.plot(k, phi**k, color=BLUE, lw=3.6)
    ax.plot(k, (1.0 + k) ** (-0.4), color=RED, lw=3.6)
    ax.set(
        xlim=(0, 100),
        ylim=(0, 0.82),
        xticks=[1, 20, 40, 60, 80, 100],
        yticks=[0, 0.2, 0.4, 0.6, 0.8],
        xlabel=r"Lag $k$",
        ylabel=r"$\rho(k)$",
    )
    ax.text(27, 0.46, r"Power law     $(1+k)^{-0.4}$", fontsize=24)
    ax.text(28, 0.065, r"AR(1)     $(2^{-0.4})^k$", fontsize=23)


def simulated_acfs():
    """Retain the original two AR(1) examples with Gaussian innovations."""
    from statsmodels.graphics.tsaplots import plot_acf
    from statsmodels.tsa.arima_process import ArmaProcess

    rng = np.random.RandomState(123)
    fig, axes = plt.subplots(2, 1, figsize=(11, 7))
    for ax, phi in zip(axes, (0.9, -0.9)):
        x = ArmaProcess([1, -phi], [1]).generate_sample(
            nsample=50000, distrvs=rng.standard_normal
        )
        plot_acf(
            x,
            lags=30,
            ax=ax,
            zero=False,
            alpha=None,
            title=rf"AR(1) sample ACF, $\phi={phi}$",
        )
    fig.tight_layout()
    save(fig, "SFEacfar1_py")


if __name__ == "__main__":
    fig = plt.figure(figsize=(12, 5))
    decay_plot(fig, [0.094, 0.18, 0.88, 0.79])
    save(fig, "SFEacfar1_decay")
    simulated_acfs()
