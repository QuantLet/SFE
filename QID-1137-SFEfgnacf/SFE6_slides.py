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
import SFEfgnacf_blocks
import SFEfgnacf_dependence
import SFEfgnacf_tail

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEfgnacf"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    16: (72, 19, 95, 300),
    20: (72, 18, 95, 300),
    22: (72, 18, 95, 300),
    23: (72, 18, 95, 300),
    24: (72, 18, 95, 300),
}
REFERENCE = {
    16: "39b38271a4a172a2ab6b591f18d85132de9b529c609e126c20eb035b07df9d42",
    20: "91207249d08902a89ed5e18c934e7a34d49600b1621e8d150959b6fd827bd20f",
    22: "a4412c84fa28ef3511d5e960edfe43c3bc1e67614ef4d1cef467e096a02c0997",
    23: "8dd0724387a3e910978078695531fc8290ad045d05b9ba04404449134851b65c",
    24: "c2b4115b0ce1cf9266a55c1126df12b2ebe2164262808491cdf8b181a9acb753",
}
CAPTIONS = {}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    if i == 16:
        SFEfgnacf_dependence.dependence(fig)
    if i == 20:
        SFEfgnacf_blocks.blocks(fig)
    if i == 22:
        SFEfgnacf_blocks.increments(fig)
    if i == 23:
        SFEfgnacf_tail.tail(fig)
    if i == 24:
        SFEfgnacf_tail.comparison(fig)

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


def hidden_figure():
    """Recreate Figure 81 on the skipped slide after slide 23."""
    import numpy as np
    from PIL import Image
    from SFEfgnacf import simulate_fgn, sample_acf

    n = 500
    rng = np.random.default_rng(20261223)
    fig, axes = plt.subplots(2, 2, figsize=(13.9, 8.88), dpi=100)
    fig.subplots_adjust(
        left=0.085, right=0.98, bottom=0.10, top=0.93, wspace=0.22, hspace=0.41
    )
    for h, (series, acf) in zip((0.2, 0.8), axes.T):
        x = simulate_fgn(n, h, rng)
        series.plot(np.arange(1, n + 1), x, color=BLUE, lw=1.6)
        series.set(xlim=(0, n), ylim=(-4, 4), xlabel="Observation", title=rf"$H={h}$")
        k = np.arange(1, 201)
        y = sample_acf(x, 200)[1:]
        acf.axhline(0, color="black", lw=1)
        for t in [-1, 1]:
            acf.axhline(t * 1.96 / np.sqrt(n), ls="--", color=BLUE, lw=1.4)
        acf.vlines(k, 0, y, color="#D9374C", lw=1.6)
        acf.set(xlim=(0, 201), ylim=(-0.45, 0.65), xlabel="Lag")
    axes[0, 0].set_ylabel("Increment")
    axes[1, 0].set_ylabel("Sample ACF")
    path = OUT / "figure_81.tiff"
    fig.savefig(path, dpi=100, transparent=True)
    fig.savefig(path.with_suffix(".png"), dpi=100, transparent=True)
    plt.close(fig)
    with Image.open(path) as pic:
        assert pic.size == (1390, 888)
        return hashlib.sha256(pic.convert("RGBA").tobytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify", action="store_true", help="Require exact reference matches"
    )
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)

    failures = []
    hidden = hidden_figure()
    print("Figure 81", hidden)
    if hidden != "a94f62ba28565133043d200e25c78d6de9c2af87023f6c38543220ce9a936bd4":
        failures.append("Figure 81")
    for i, expected in REFERENCE.items():
        with mpl.rc_context({"font.size": LAYOUT[i][1]}):
            actual = render(i)
        if expected != actual:
            failures.append(i)
        print(i, "MATCH" if actual == expected else "DIFF", actual)
    if failures and args.verify:
        raise SystemExit(
            f"Graphic differences on {failures}. Check fonts, input data and package versions."
        )


if __name__ == "__main__":
    main()
