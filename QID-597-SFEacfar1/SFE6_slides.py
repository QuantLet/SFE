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
import SFEacfar1
import SFEacfar1_sums

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEacfar1"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {7: (100, 19, 0, 640), 8: (72, 19, 95, 360)}
REFERENCE = {
    7: "ae7a8c05f3efc622fa0bd081e8aa106e706f280f40793dee1ad60f779d052436",
    8: "54a54c80efc7e347e8491104f9b4d9b6af332ca8d348aba141866a2460f53b24",
}
CAPTIONS = {}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    if i == 7:
        SFEacfar1.decay_plot(fig, [0.098, 0.334, 0.873, 0.429])
    if i == 8:
        SFEacfar1_sums.partial_sums(fig)

    if 8 <= i <= 12:
        # These labels are native editable equations in Keynote.
        for artist in list(fig.axes[0].texts):
            if (
                artist.get_text().startswith("$")
                and artist.get_text().endswith("$")
                and artist.get_color() == "black"
            ):
                artist.remove()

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
