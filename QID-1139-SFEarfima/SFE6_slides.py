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
import SFEarfima_ML
import SFEarfima_decay
import SFEarfima_diagnostics
import SFEarfima_memory
import SFEarfima_response

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEarfima"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    9: (72, 19, 95, 303),
    10: (72, 19, 95, 360),
    13: (72, 19, 95, 300),
    25: (72, 18, 95, 300),
    26: (72, 18, 95, 300),
    29: (72, 18, 95, 300),
    30: (72, 18, 95, 300),
    37: (72, 18, 95, 300),
}
REFERENCE = {
    9: "5eb2f8af7aea08d779d7b04005ac373a63d69b5609e815c9b25bce5d3b8b1000",
    10: "b169d6b275bb85f263ea8a8b7d51d5907c0e2315caf8e9e020f9574ac5fbd142",
    13: "a68c6ec42bb4785e808a4faf1aa654af19f3028e5d301d97fab0c475a17e6c62",
    25: "f5c87d048ab5c2d4371f053964fb8cf8985fce70e5c33556b7bd30f9cf137a37",
    26: "a0bab4b226668fef3767c13dafc66fca7ab320c8ebadeeaa1e74d71868f993d4",
    29: "7c05d8977c9b68e893f1448f74e8e84ea2841b5ca4d22ea887d7938fcd5aa722",
    30: "5bc80068df3ea826200698a8c23ff48ef6669fb705bcb2a4e84e5c917a453f16",
    37: "cc0e44819ebdea74cb3fc50dcc9e89fc789b9819df1c164f724d028e9907d3ed",
}
CAPTIONS = {29: ("", 14, 5), 30: ("Sowell (1992)", 14, 5), 37: ("", 14, 5)}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    if i == 9:
        SFEarfima_memory.memory(fig)
    if i == 10:
        SFEarfima_memory.spectrum(fig)
    if i == 13:
        SFEarfima_decay.decay(fig)
    if i == 25:
        SFEarfima_diagnostics.shift(fig)
    if i == 26:
        SFEarfima_diagnostics.differences(fig)
    if i == 29:
        SFEarfima_ML.domains(fig)
    if i == 30:
        SFEarfima_ML.likelihood(fig)
    if i == 37:
        SFEarfima_response.response(fig)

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
