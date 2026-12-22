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


def load_dax(path=None):
    """Yahoo Finance ^GDAXI adjusted closes from a fixed public snapshot or local date,value CSV."""
    from urllib.request import urlopen
    import csv

    source = (
        "https://raw.githubusercontent.com/achl0902-web/back-testing/"
        "1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv"
    )
    if path:
        raw = Path(path).read_text(encoding="utf-8-sig")
    else:
        with urlopen(source, timeout=30) as response:
            raw = response.read().decode("utf-8-sig")
    rows = [
        (day, float(value))
        for day, value in csv.reader(raw.splitlines())
        if "2018-01-02" <= day <= "2026-12-21"
    ]
    dates = np.array([day for day, _ in rows], dtype="datetime64[D]")
    prices = np.array([price for _, price in rows])
    if (
        len(prices) != 2279
        or np.any(np.diff(dates).astype(int) <= 0)
        or not np.all(np.isfinite(prices) & (prices > 0))
        or str(dates[0]) != "2018-01-02"
        or str(dates[-1]) != "2026-12-21"
    ):
        raise ValueError("Check the daily DAX sample and dates.")
    return dates[1:], 100 * np.diff(np.log(prices))


def returns_plot(fig, box, dates, r):
    ax = fig.add_axes(box)
    ax.vlines(np.arange(len(r)), 0, r, color=BLUE, lw=1.05)
    years = np.arange(2018, 2027, 2).astype(str)
    ax.set_xticks(np.searchsorted(dates, years.astype("datetime64[D]")), years)
    ax.set(
        xlim=(-2, len(r)),
        ylim=(-14, 12),
        yticks=[-12, -6, 0, 6, 12],
        ylabel=r"$r_t$ (%)",
    )


if __name__ == "__main__":
    import sys

    dates, r = load_dax(sys.argv[1] if len(sys.argv) > 1 else None)
    fig = plt.figure(figsize=(12, 5))
    returns_plot(fig, [0.105, 0.14, 0.87, 0.82], dates, r)
    save(fig, "SFEDAXlogreturns_SFE6")
