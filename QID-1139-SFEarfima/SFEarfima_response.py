"""Statistics of Financial Markets, sixth edition, Chapter 14. ARFIMA, 2026-12-23."""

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


def response(fig):
    """Impulse responses of (1-phi L)(1-L)^d z_t = epsilon_t."""
    ax = fig.add_axes([.11,.23,.85,.71])
    k = np.arange(101)
    phi = .6
    for d, c, y, label in [(0., BLUE, .017, r"AR(1)    $d=0$"),
                           (.3, RED, .135, r"ARFIMA(1, 0.3, 0)")]:
        b = np.r_[1., np.cumprod((k[1:]-1+d)/k[1:])]
        psi = np.convolve(b, phi**k)[:len(k)]
        np.testing.assert_allclose(psi[1:]-phi*psi[:-1], b[1:], atol=1e-14)
        print(d, psi[20], psi[100])
        ax.semilogx(k, psi, lw=3.4, color=c)
        ax.text(25, y, label, color=c, fontsize=21)
    ax.set(xlim=(5,100), ylim=(-.012,.42), xticks=[5,10,20,40,60,100], xticklabels=["5","10","20","40","60","100"],
           xlabel=r"Horizon  $k$", ylabel=r"Shock response  $\psi_k$")


if __name__ == "__main__":
    fig = plt.figure(figsize=(12.5,5.25))
    response(fig)
    for ext in (".pdf",".png"):
        fig.savefig(Path(__file__).with_suffix(ext), transparent=True, dpi=180)
