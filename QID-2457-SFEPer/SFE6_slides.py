"""Render the embedded transparent graphics for SFE6 chapter 14.
Run python SFE6_slides.py in the QuantLet folder. The optional --verify
compares the generated PDF bytes with the deck, excluding creation time.
"""

from pathlib import Path
import hashlib
import re
import argparse
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.transforms import Affine2D
import numpy as np
import SFEPer_DAX
import SFEPer_Whittle

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEPer"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    28: (72, 18, 95, 300),
    31: (72, 18, 95, 300),
    32: (72, 18, 95, 300),
    33: (72, 18, 95, 300),
    34: (72, 18, 95, 300),
    35: (72, 18, 95, 300),
}
REFERENCE = {
    28: "f6c27a86ba79315292309f4314e21a73b25fe80e426b883a688574bc4c66a8a2",
    31: "467bd21562be369996b72f9f9bf58cdf5d66a67a042ee2d61339d2263ef5cdf8",
    32: "f1c3596f593965e7ba8d7d4b8028527ca02f5a498325c1086a2a667dec7f1a00",
    33: "53272915dffc291861786c8f6c0a75ea4b6eb1a21246911e2761b9d262dbee0a",
    34: "a1d0858cbf8494898952d3060ba3b4c5f88e59d0f9a92272c7aac5e2668aeaef",
    35: "bc934460b557509ee9ca6ffb6de87c46d7a45cf3baeaf82375f88cafded1e88e",
}
CAPTIONS = {
    28: (
        "Yahoo Finance   ^GDAXI   ·   2005–2026   ·   Lobato and Robinson (1998)",
        14,
        5,
    ),
    31: (
        "Yahoo Finance   ^GDAXI   ·   2005–2026   ·   Geweke and Porter-Hudak (1983)",
        14,
        5,
    ),
    32: ("Yahoo Finance   ^GDAXI   ·   2005–2026", 14, 5),
    33: ("Yahoo Finance   ^GDAXI   ·   2005–2026   ·   Robinson (1995)", 14, 5),
    34: ("Yahoo Finance   ^GDAXI   ·   2005–2026   ·   74 frequencies", 14, 5),
    35: (
        "DAX   ·   2005–2026   ·   Pointwise 95% intervals   ·   Robinson (1995)",
        14,
        5,
    ),
}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    source = ROOT / "GDAXI.csv"
    if not source.exists():
        source = None
    returns = 100 * np.diff(np.log(SFEPer_DAX.sample(source)[1]))
    if i == 28:
        SFEPer_DAX.test(fig, returns)
    if i == 31:
        SFEPer_DAX.regression(fig, returns)
    if i == 32:
        SFEPer_DAX.bandwidth(fig, returns)
    if i == 33:
        SFEPer_Whittle.spectrum(fig, returns)
    if i == 34:
        SFEPer_Whittle.profile(fig, returns)
    if i == 35:
        SFEPer_Whittle.bandwidth(fig, returns)

    if height != 640:
        for ax in fig.axes:
            x, y, w, h = ax.get_position().bounds
            ax.set_position([x, (bottom + height * y) / 640, w, height * h / 640])
    if i in CAPTIONS:
        text, size, x = CAPTIONS[i]
        fig.text(x, 20, text, size=size, va="center", transform=pt)
    title = fig.text(
        828, 20, LABEL, va="center", ha="right", size=18, color=BLUE, transform=pt
    )
    fig.canvas.draw()
    left = title.get_window_extent().transformed(pt.inverted()).x0
    logo = fig.add_axes([(left - 39) / 900, 6 / 640, 29 / 900, 29 / 640])
    logo.imshow(plt.imread(ROOT / "SFE6_QuantLet.png"))
    logo.axis("off")
    fig.add_artist(
        mpl.lines.Line2D([left, 828], [8, 8], transform=pt, color=BLUE, lw=0.8)
    )
    pdf = OUT / f"slide_{i:02}.pdf"
    fig.savefig(pdf, transparent=True, dpi=240)
    fig.savefig(pdf.with_suffix(".png"), transparent=True, dpi=144)
    plt.close(fig)
    content = re.sub(rb"/CreationDate \([^)]*\)", b"", pdf.read_bytes())
    return hashlib.sha256(content).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify", action="store_true", help="Require exact reference matches"
    )
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)

    failures = []
    for i, expected in REFERENCE.items():
        with mpl.rc_context({"font.size": LAYOUT[i][1]}):
            actual = render(i)
        if expected != actual:
            failures.append(i)
        print(i, "MATCH" if actual == expected else "DIFF", actual)
    if failures and args.verify:
        raise SystemExit(
            f"PDF differences on {failures}. Check fonts, input data and package versions."
        )


if __name__ == "__main__":
    main()
