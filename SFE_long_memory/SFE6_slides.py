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
import SFE_long_memory

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SFE6_figures"
LABEL = "SFE_long_memory"
BLUE = "#0B4574"
# Slide number maps to figure DPI, font size, bottom margin and plot height in points.
LAYOUT = {
    47: (72, 17, 90, 280),
    48: (72, 17, 90, 280),
    49: (72, 17, 90, 280),
    50: (72, 17, 90, 280),
    51: (72, 17, 90, 280),
    52: (72, 17, 90, 280),
    53: (72, 17, 90, 280),
    54: (72, 17, 90, 280),
    55: (72, 17, 90, 280),
    56: (72, 17, 90, 280),
    57: (72, 17, 90, 280),
    58: (72, 17, 90, 280),
    59: (72, 17, 90, 280),
    60: (72, 17, 90, 280),
    61: (72, 17, 90, 280),
    62: (72, 17, 90, 280),
    63: (72, 17, 90, 280),
    64: (72, 17, 90, 280),
    65: (72, 17, 90, 280),
    66: (72, 17, 90, 280),
    67: (72, 17, 90, 280),
    68: (72, 17, 90, 280),
    69: (72, 17, 90, 280),
    70: (72, 17, 90, 280),
    71: (72, 17, 90, 280),
    72: (72, 17, 90, 280),
    73: (72, 17, 90, 280),
}
REFERENCE = {
    47: "833d1baccad092f0cfa4bd4b85aaa653f7deae58ab9c7999c573c975a0cfe2d1",
    48: "a39c8937a820a21158d362268667fe9dd2cd4d8ff182aa58cbdc9ea59e1b4ee7",
    49: "d51c2b145b31e320380546cb36b21e791a42aca889663d6c61c54d58dd2bfa8f",
    50: "440b591e1a46c57c99e8c08d97c2c0c32d80e7129be02ff1961ac6dfb4c4bcae",
    51: "8de54fa80ff0941e0820af5728e087adf361039887baba2a3eec4b3586dcb548",
    52: "824d3872d89788f79a26ca7c57f96c2e151da522e70a93baef4bbf9fff24342a",
    53: "0c5f11b214b3f00d5a9b86a318a0ad817e1512fc14a6cec93a9a6e6a30d51b9b",
    54: "fb1a67b18ad1bbcd507a184d2db98221cb2a1845d62a18cf20e46be3ee17fbd3",
    55: "0f751369c738bf648b364c087df462c4f28a1be3581e9e39ce36f67dcb959163",
    56: "ff2e6413f1da12a03d529a11c4563f70523515cc4a4d508adb08c8564e4bc12e",
    57: "8df240ea936d6d44afae0950e53561123fe30ffe8cd3093887701ccaf4415aad",
    58: "7d82cf57f438d190653a8a20320cb90337f198205484b41096390cc2693f00fb",
    59: "198036c5c650b3c252dafd787a85e1f540a334dbc3ff86ba2c0db78fed43bb2f",
    60: "daee8085dc2234b553faf89c224da46c71b505813595b60daa0332edc5bc6962",
    61: "d7ba754bb52a63a65abfe252651f7feda33e00c8e361128214697744d656131c",
    62: "5088a136d52765e62dbf95826cbeccba59309ec700f50a014a9487fa5bda9b45",
    63: "4cbca16ba0b9d2fb6666d8e047f0fe31bbb73e3d5c3aaac7777bd8a2cbf2094e",
    64: "7b639cbef23323e1ad98c432b93805d446b94ae69938965e7700a3c554e580f2",
    65: "928972741ad68b4e23fad08a1d92eea53705450c5b3eb24e57cd54b3ffa56977",
    66: "d3b194e555c0c1c08b07f6851b1d95b83cecd98b7c326cc7655d80beebd226f1",
    67: "273ffa27ea4ccd84df95e3e3e12c49bcb55f012f1a63f9a6aaf47fb3f1db038f",
    68: "18b0ca1198931a813f784639038043511f7cdb1382c9de6f843d8ebfa7458635",
    69: "247c246340710fe8abed29e022d5868cf9db2f4bbc05e2f20281526f4b61fe6f",
    70: "adb8c1763172d5c679f6416425823c253d32d4768c40e57e96e5d9c5f4d5f8f2",
    71: "b156186e5e023709cd67e30434e7bfc2ea0ddd43abec6738b7e6297d3c6b90c4",
    72: "58dd1418d1776a7ee9daeeae53c9ca26c504a51eb03064bedac7a0d91363cf9b",
    73: "41392b427810aa363b6eac718f37815d96c20b0fef5a075fc2ab0995eff4e6bf",
}
CAPTIONS = {
    47: ("Daily index returns   ·   January 2005 to 21 December 2026", 13.5, 5),
    48: ("Daily log returns (%)   ·   The count includes gains and losses", 13.5, 5),
    49: (
        "Sample autocorrelation at lag one   ·   January 2005 to December 2026",
        13.5,
        5,
    ),
    50: (
        "Absolute returns   ·   Red marks V/S above the 5% critical value of 0.1869",
        13.5,
        5,
    ),
    51: ("Local Whittle estimates for absolute returns", 13.5, 5),
    52: (
        "Absolute returns   ·   Approximate 95% intervals under stationary long memory",
        13.5,
        5,
    ),
    53: (
        "Daily volatility forecasts (%)   ·   First 127 sessions of 2020   ·   Fixed filters",
        13.5,
        5,
    ),
    54: (
        "2020–2026   ·   Red marks lower mean loss   ·   Correlation of volatility forecasts",
        13.5,
        5,
    ),
    55: ("Five-session realized volatility (%)   ·   No overlapping blocks", 13.5, 5),
    56: (
        "Realized volatility (%)   ·   Constant included   ·   KPSS 5% critical value 0.463",
        13.5,
        5,
    ),
    57: ("Five-session volatility (%)   ·   KPSS 5% critical value 0.463", 13.5, 5),
    58: (
        "Volatility ACF   ·   Red lines show pointwise 95% white noise bounds",
        13.5,
        5,
    ),
    59: (
        "Volatility ACF   ·   Red lines show pointwise 95% white noise bounds",
        13.5,
        5,
    ),
    60: ("Five-session volatility   ·   Red marks estimates at or above 0.5", 13.5, 5),
    61: (
        "GPH estimates for five-session volatility   ·   Red marks estimates at or above 0.5",
        13.5,
        5,
    ),
    62: ("Five-session volatility   ·   Red marks V/S above 0.1869", 13.5, 5),
    63: (
        "Lobato–Robinson scores for volatility   ·   Lower critical value −1.96",
        13.5,
        5,
    ),
    64: (
        "Daily log returns (%)   ·   Constant included   ·   January 2005 to December 2026",
        13.5,
        5,
    ),
    65: (
        "Daily log returns (%)   ·   Large moves exceed 5% in absolute value",
        13.5,
        5,
    ),
    66: (
        "Squared returns   ·   Red lines show pointwise 95% white noise bounds",
        13.5,
        5,
    ),
    67: (
        "Squared returns   ·   Red lines show pointwise 95% white noise bounds",
        13.5,
        5,
    ),
    68: ("Ljung–Box p-values   ·   Red marks failure to reject at 5%", 13.5, 5),
    69: ("Squared daily returns   ·   Range across the three bandwidths", 13.5, 5),
    70: ("Squared daily returns   ·   Range across three bandwidths", 13.5, 5),
    71: ("Squared daily returns   ·   Red marks V/S above 0.1869", 13.5, 5),
    72: (
        "Lobato–Robinson scores   ·   Dashed lines mark the two-sided 5% critical values",
        13.5,
        5,
    ),
    73: (
        "Local Whittle estimates at the middle bandwidth   ·   January 2005 to December 2026",
        13.5,
        5,
    ),
}


def render(i):
    # The figure is inserted at 900 by 640 points. Keynote supplies the
    # editable equations, bullets and title in a separate layer.
    dpi, _, bottom, height = LAYOUT[i]
    fig = plt.figure(figsize=(900 / 72, 640 / 72), dpi=dpi)
    pt = Affine2D().scale(1 / 900, 1 / 640) + fig.transFigure
    SFE_long_memory.plot(fig, i)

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
    try:
        SFE_long_memory.ROOT = OUT
        SFE_long_memory.calculate()
        render_all(args)
    finally:
        SFE_long_memory.ROOT = ROOT


def render_all(args):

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
