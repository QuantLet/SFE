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
import SFEtimegarch_memory
import SFEtimegarch_power

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFEtimegarch"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    40: (72, 18, 95, 300),
    41: (72, 18, 95, 300),
    42: (72, 18, 95, 300),
    43: (72, 18, 95, 300),
    44: (72, 18, 95, 300),
    45: (72, 18, 95, 300),
    46: (72, 18, 95, 300),
}
REFERENCE = {
    40: "30e904904a39850728eb2c2218aa0c4b23332e0958fd32a7b4193fe2a1f99635",
    41: "6b196ab4ad8d9d649215cb419628283ae401b11495cb13926f553d800367dd6e",
    42: "acbbe782b0324b2537a7c79a56e806bff767165421cdf83fa88f86e250113ab2",
    43: "f12792a813de58bbc6fc6cc416518f905fae43f16589f9f96cb6e2042925fb30",
    44: "1d4159882813313db897bff27c91221fcb1b5396ddde349a3bcaf78d3642b991",
    45: "f4a8d2a92c0aaf95978f71f70c635833f17975994d8dc8e604916c789e435cbf",
    46: "8009b173962b94bc000a961d5155a759ee8791c9532014cc3d68a81beae2745e",
}
CAPTIONS = {
    40: ("GARCH(1, 1)   ·   1,000 simulated observations", 14, 5),
    41: ("", 14, 5),
    42: ("Baillie, Bollerslev and Mikkelsen (1996)", 14, 5),
    43: ("Baillie, Bollerslev and Mikkelsen (1996)", 14, 5),
    44: ("Ding, Granger and Engle (1993)", 14, 5),
    45: ("Tse (1998)   ·   FIAPARCH(0, d, 0)", 14, 5),
    46: ("Davidson (2004)   ·   Equal mixture", 14, 5),
}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    if i == 40:
        SFEtimegarch_memory.clusters(fig)
    if i == 41:
        SFEtimegarch_memory.persistence(fig)
    if i == 42:
        SFEtimegarch_memory.tail(fig)
    if i == 43:
        SFEtimegarch_power.mass(fig)
    if i == 44:
        SFEtimegarch_power.news(fig)
    if i == 45:
        SFEtimegarch_power.asymmetry(fig)
    if i == 46:
        SFEtimegarch_power.mixture(fig)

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
