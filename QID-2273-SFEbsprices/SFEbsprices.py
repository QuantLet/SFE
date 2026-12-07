#!/usr/bin/env python3
"""Transparent two-panel Black–Scholes call-price comparison.

Matches the SFEbsprices R example and uses only the Python standard library.
Edit the parameters below, then run this file to write SFEbsprices_py.png.
"""

import math
import struct
import zlib
from pathlib import Path


# QuantLet parameters
STRIKE = 100.0
RATE = 0.10
SPOT_MIN, SPOT_MAX = 0.0, 170.0
TAU_LONG = 0.60
TAU_SHORT = 0.003
VOLATILITIES = (0.15, 0.30)
SPOT_STEP = 1.0

WIDTH, HEIGHT = 1400, 850
OUTFILE = Path(__file__).with_name("SFEbsprices_py.png")
PIXELS = bytearray(WIDTH * HEIGHT * 4)

BLUE = (11, 69, 116, 255)
RED = (217, 55, 76, 255)
INK = (38, 45, 50, 255)
TICK = (66, 73, 78, 255)


# Small vector font for labels and tick values; no external font package needed.
FONT = {
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "10000", "11110", "00001", "00001", "11110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    ".": ("00000", "00000", "00000", "00000", "00000", "00110", "00110"),
    "=": ("00000", "11111", "00000", "11111", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    ",": ("00000", "00000", "00000", "00000", "00110", "00100", "01000"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01110"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


def pixel(x, y, color):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        i = (y * WIDTH + x) * 4
        PIXELS[i:i + 4] = bytes(color)


def line(p0, p1, color, width=1, dashed=False):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    n = max(1, int(max(abs(dx), abs(dy))))
    radius = max(0, width // 2)
    for k in range(n + 1):
        if dashed and (k // 10) % 2:
            continue
        x, y = x0 + dx * k / n, y0 + dy * k / n
        for oy in range(-radius, radius + 1):
            for ox in range(-radius, radius + 1):
                pixel(x + ox, y + oy, color)


def polyline(points, color, width=1, dashed=False):
    """Draw a continuous path; dash phase carries across short curve segments."""
    phase_distance = 0.0
    dash_length, gap_length = 12.0, 8.0
    for p0, p1 in zip(points[:-1], points[1:]):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        length = math.hypot(dx, dy)
        if length == 0:
            continue
        position = 0.0
        while position < length:
            if not dashed:
                next_position = length
                draw = True
            else:
                phase = phase_distance % (dash_length + gap_length)
                draw = phase < dash_length
                boundary = dash_length if draw else dash_length + gap_length
                step = boundary - phase
                next_position = min(length, position + step)
            if draw:
                a = position / length
                b = next_position / length
                line((p0[0] + a * dx, p0[1] + a * dy),
                     (p0[0] + b * dx, p0[1] + b * dy), color, width)
            travelled = next_position - position
            position = next_position
            phase_distance += travelled


def text(x, y, label, color=INK, scale=2, centered=False, halo=True):
    label = label.upper()
    step = 6 * scale
    if centered:
        x -= (len(label) * step - scale) / 2
    lit = []
    for j, char in enumerate(label):
        glyph = FONT.get(char, FONT[" "])
        for row, pattern in enumerate(glyph):
            for col, bit in enumerate(pattern):
                if bit == "1":
                    x0 = int(round(x + j * step + col * scale))
                    y0 = int(round(y + row * scale))
                    for dy in range(scale):
                        for dx in range(scale):
                            lit.append((x0 + dx, y0 + dy))
    if halo:
        for x0, y0 in lit:
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    pixel(x0 + dx, y0 + dy, (255, 255, 255, 255))
    for x0, y0 in lit:
        pixel(x0, y0, color)


def normal_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def black_scholes_call(spot, strike, rate, tau, sigma):
    if tau <= 0:
        return max(spot - strike, 0.0)
    if spot <= 0:
        return 0.0
    root_tau = math.sqrt(tau)
    d1 = (math.log(spot / strike) + (rate + 0.5 * sigma * sigma) * tau) / (sigma * root_tau)
    d2 = d1 - sigma * root_tau
    return spot * normal_cdf(d1) - strike * math.exp(-rate * tau) * normal_cdf(d2)


def png_chunk(tag, data):
    payload = tag + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload) & 0xffffffff)


def save_png(path):
    stride = WIDTH * 4
    rows = bytearray()
    for y in range(HEIGHT):
        rows.append(0)
        start = y * stride
        rows.extend(PIXELS[start:start + stride])
    header = struct.pack(">2I5B", WIDTH, HEIGHT, 8, 6, 0, 0, 0)
    payload = b"\x89PNG\r\n\x1a\n"
    payload += png_chunk(b"IHDR", header)
    payload += png_chunk(b"IDAT", zlib.compress(bytes(rows), 7))
    payload += png_chunk(b"IEND", b"")
    path.write_bytes(payload)


def draw_panel(x0, title, sigma):
    y0, width, height = 150, 500, 500
    x1, y1 = x0 + width, y0 + height
    spots = [SPOT_MIN + i * SPOT_STEP for i in range(int((SPOT_MAX - SPOT_MIN) / SPOT_STEP) + 1)]
    long_prices = [black_scholes_call(s, STRIKE, RATE, TAU_LONG, sigma) for s in spots]
    short_prices = [black_scholes_call(s, STRIKE, RATE, TAU_SHORT, sigma) for s in spots]
    y_max = max(long_prices)

    def xy(spot, price):
        px = x0 + (spot - SPOT_MIN) / (SPOT_MAX - SPOT_MIN) * width
        py = y1 - price / y_max * height
        return px, py

    # Axes and ticks, with no opaque chart pane or grid fill.
    line((x0, y0), (x0, y1), INK, 2)
    line((x0, y1), (x1, y1), INK, 2)
    for value in (0, 20, 40, 60, 80):
        if value > y_max:
            continue
        py = y1 - value / y_max * height
        line((x0 - 6, py), (x0, py), TICK, 2)
        text(x0 - 18, py - 7, str(value), centered=True)
    for value in (0, 50, 100, 150):
        px = x0 + (value - SPOT_MIN) / (SPOT_MAX - SPOT_MIN) * width
        line((px, y1), (px, y1 + 6), TICK, 2)
        text(px, y1 + 16, str(value), centered=True)

    # Long maturity is solid blue; near-expiry maturity is dotted red.
    for prices, color, dashed in ((long_prices, BLUE, False), (short_prices, RED, True)):
        points = [xy(s, p) for s, p in zip(spots, prices)]
        polyline(points, color, 4, dashed)

    text((x0 + x1) / 2, 75, title, color=INK, centered=True, scale=3)
    text(x0 - 72, y0 - 20, "C(S,TAU)", centered=True)
    text((x0 + x1) / 2, y1 + 48, "S", centered=True, scale=3)


def main():
    draw_panel(160, "SIGMA=0.15", VOLATILITIES[0])
    draw_panel(780, "SIGMA=0.30", VOLATILITIES[1])

    # Shared legend centered below both panels.
    legend_y = 760
    line((455, legend_y + 7), (515, legend_y + 7), BLUE, 4)
    text(525, legend_y, "TAU=0.60", scale=2)
    line((730, legend_y + 7), (790, legend_y + 7), RED, 4, dashed=True)
    text(800, legend_y, "TAU=0.003", scale=2)

    save_png(OUTFILE)
    print("Wrote %s" % OUTFILE)
    for sigma in VOLATILITIES:
        peak = black_scholes_call(STRIKE, STRIKE, RATE, TAU_SHORT, sigma)
        print("sigma=%.2f; near-expiry ATM call=%.6f" % (sigma, peak))


if __name__ == "__main__":
    main()
