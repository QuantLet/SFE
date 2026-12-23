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
import SFEDAXlogreturns
import SFEDAXlogreturns_2005
import SFEDAXlogreturns_hurst
import SFEDAXlogreturns_memory
import SFEDAXlogreturns_vs

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEDAXlogreturns"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    2: (100, 19, 0, 640),
    5: (100, 18, 92, 371),
    21: (72, 18, 95, 300),
    27: (72, 18, 95, 300),
    36: (72, 18, 95, 300),
}
REFERENCE = {
    2: "f1cb2187cd8af86ee0fcaa77636bc179686477e0d17f11b5015aa219cc3276f9",
    5: "160e6ef2568540d0e8bbd677659e54f31b9b0ae4e27efccbed248fb6a56f745d",
    21: "54347a6b76c71ed692e4b9ed2f79de05435eff3ffad5f8ac549aa29d2abc4795",
    27: "f143521f3b7e0496f3c35f124c0df76df5939a52c1d553dca7a627b4ce905819",
    36: "b6dfa4d10c39cc3c05d388201ed4e26958d60ff46538866ec400cc7b52d42386",
}
CAPTIONS = {
    2: (
        "Yahoo Finance   ^GDAXI     ·     02.01.2018 – 21.12.2026     ·     2,278 returns",
        16,
        6,
    ),
    5: ("Yahoo Finance   ^GDAXI     ·     03.01.2005 – 21.12.2026", 16, 6),
    21: ("Yahoo Finance   ^GDAXI   ·   2005–2026   ·   Median of 500 shuffles", 15, 5),
    27: ("Yahoo Finance   ^GDAXI   ·   2005–2026   ·   Giraitis et al. (2003)", 15, 5),
    36: ("Yahoo Finance   ^GDAXI   ·   2005–2026", 14, 5),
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
    if i == 2:
        SFEDAXlogreturns.returns_plot(
            fig, [0.105, 0.32, 0.868, 0.42], *SFEDAXlogreturns.load_dax(source)
        )
    if i == 5:
        SFEDAXlogreturns_2005.draw(fig, *SFEDAXlogreturns_2005.sample(source))
    if i == 21:
        SFEDAXlogreturns_hurst.draw(fig, SFEDAXlogreturns_hurst.sample(source)[1])
    if i == 27:
        SFEDAXlogreturns_vs.draw(fig, SFEDAXlogreturns_vs.sample(source)[1])
    if i == 36:
        SFEDAXlogreturns_memory.memory(
            fig, 100 * np.diff(np.log(SFEDAXlogreturns_memory.sample(source)[1]))
        )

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
