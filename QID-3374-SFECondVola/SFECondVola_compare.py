"""Statistics of Financial Markets, sixth edition, Chapter 14. Volatility, 2026-12-23."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 18,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)

from urllib.request import urlopen
from io import BytesIO

ROOT = Path(__file__).resolve().parent
URL = "https://raw.githubusercontent.com/QuantLet/SFE/bb766616df6f794a197532813199bae79a61fa0c/QID-3374-SFECondVola/"
ASSETS = ["FTSE 100", "Bayer", "Siemens", "Volkswagen"]


def forecasts():
    """Use original observation indices. No dates or realized targets are supplied."""
    pairs = []
    for ticker, n in zip(["ftse", "bayer", "siemens", "vw"], [1715, 1770, 1770, 1770]):
        pair = []
        for model in ["FIAPARCH", "HYGARCH"]:
            name = f"ConVola({model}){ticker}.txt"
            path = ROOT / name
            if not path.exists():
                with urlopen(URL + name, timeout=40) as response:
                    path = BytesIO(response.read())
            x = np.loadtxt(path)
            assert x.shape == (n,) and np.all(np.isfinite(x)) and x.min() >= 0
            pair.append(x)
        pairs.append(pair)
    return pairs


def paths(fig, pairs):
    for i, ((x, y), name, top) in enumerate(zip(pairs, ASSETS, [14, 130, 32, 32])):
        ax = fig.add_axes([.055 + .515*(i%2), .58 - .48*(i//2), .397, .34])
        t = np.arange(1, len(x)+1)
        ax.plot(t, x, color=BLUE, lw=1.35)
        ax.plot(t, y, color=RED, lw=1.1)
        ax.set(xlim=(1, len(x)), ylim=(0, top), xticks=[1, 850, len(x)],
               yticks=[0, 60, 120] if i == 1 else [0, 6, 12] if not i else [0, 15, 30])
        ax.tick_params(labelsize=14, pad=2)
        ax.text(.985, .96, name, transform=ax.transAxes, ha="right", va="top", fontsize=17)
        if i == 1:
            k = y.argmax()
            ax.text(t[k]+38, y[k], f"{y[k]:.2f}", color=RED, va="center", fontsize=14)


def agreement(fig, pairs):
    ax = fig.add_axes([.21, .22, .73, .74])
    for i, ((x, y), name) in enumerate(zip(pairs, ASSETS)):
        rho = np.corrcoef(x, y)[0, 1]
        print(name, len(x), rho, x.max(), y.max())
        assert 0 < rho < 1
        ax.hlines(i, 0, rho, color=BLUE, lw=3)
        ax.plot(rho, i, "o", ms=11, color=BLUE)
        ax.text(rho+.023, i, f"{rho:.3f}", va="center", fontsize=18)
    ax.set(yticks=range(4), yticklabels=ASSETS, ylim=(3.5, -.5),
           xlim=(0, 1.12), xticks=np.linspace(0, 1, 6), xlabel="Correlation between forecasts")
    ax.spines["bottom"].set_bounds(0, 1)


if __name__ == "__main__":
    pairs = forecasts()
    for draw in (paths, agreement):
        fig = plt.figure(figsize=(12.5, 4.17))
        draw(fig, pairs)
        for ext in ["pdf", "png"]:
            fig.savefig(ROOT / f"SFECondVola_{draw.__name__}.{ext}", transparent=True, dpi=180)
        plt.close(fig)
