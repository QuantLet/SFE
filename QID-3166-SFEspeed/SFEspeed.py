#!/usr/bin/env python3
"""Transparent SVG plot of Black–Scholes call speed (d Gamma / d S).

This standalone script uses only the Python standard library. Run it in Spyder
or from a terminal; it writes SFEspeed_py.svg beside the script.
The contract inputs and ranges are easy to edit in the USER SETTINGS block.
"""

import math
from pathlib import Path


# User settings (same ranges as the QuantLet example, with explicit BS inputs)
S_MIN, S_MAX = 50.0, 150.0
TAU_MIN, TAU_MAX = 0.05, 1.0
STRIKE = 100.0
RATE = 0.01
DIVIDEND = 0.0
VOL = 0.35
S_STEPS = 60
TAU_STEPS = 60

OUTFILE = Path(__file__).with_name("SFEspeed_py.svg")


def normal_pdf(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def call_speed(spot, tau, strike=STRIKE, rate=RATE, dividend=DIVIDEND, vol=VOL):
    """Return d Gamma / d S for a European call under Black–Scholes."""
    root_tau = math.sqrt(tau)
    carry = rate - dividend
    d1 = (math.log(spot / strike) + (carry + 0.5 * vol * vol) * tau) / (vol * root_tau)
    gamma = math.exp(-dividend * tau) * normal_pdf(d1) / (spot * vol * root_tau)
    # This is the analytical derivative of Gamma with respect to spot. The
    # QuantLet's R line has ``d1 / sig * sqrt(tau)``; the standard derivative
    # requires division by ``sig * sqrt(tau)``.
    return -gamma / spot * (1.0 + d1 / (vol * root_tau))


def mix(c1, c2, amount):
    return tuple(round(a + amount * (b - a)) for a, b in zip(c1, c2))


def speed_colour(value, limit):
    """Quantlet blue for positive speed, red for negative, white at zero."""
    red = (217, 55, 76)
    neutral = (250, 250, 250)
    blue = (11, 69, 116)
    t = max(-1.0, min(1.0, value / limit))
    rgb = mix(neutral, blue, t) if t >= 0 else mix(neutral, red, -t)
    return "#%02x%02x%02x" % rgb


def project(u, v, z, z_min, z_max):
    """Simple orthographic projection from normalized (tau, S, speed)."""
    z_unit = (z - z_min) / (z_max - z_min) if z_max > z_min else 0.5
    x = 340.0 + 620.0 * u + 190.0 * v
    y = 735.0 - 135.0 * u - 115.0 * v - 310.0 * z_unit
    return x, y


def svg_text(x, y, text, size=17, anchor="middle", weight="normal", rotate=None):
    transform = ' transform="rotate(%s %s %s)"' % (rotate, x, y) if rotate is not None else ""
    return ('<text x="%.1f" y="%.1f" text-anchor="%s" font-family="Arial,Helvetica,sans-serif" '
            'font-size="%s" font-weight="%s" fill="#252a31"%s>%s</text>') % (
                x, y, anchor, size, weight, transform, text)


def render_svg():
    s_values = [S_MIN + (S_MAX - S_MIN) * i / (S_STEPS - 1) for i in range(S_STEPS)]
    tau_values = [TAU_MIN + (TAU_MAX - TAU_MIN) * j / (TAU_STEPS - 1) for j in range(TAU_STEPS)]
    values = [[call_speed(s, tau) for tau in tau_values] for s in s_values]
    z_min = min(min(row) for row in values)
    z_max = max(max(row) for row in values)
    color_limit = max(abs(z_min), abs(z_max))

    pieces = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="920" viewBox="0 0 1400 920">',
        '<title>Black–Scholes call option speed surface</title>',
        '<desc>Transparent 3D surface of d Gamma / d S over time to maturity and asset price.</desc>',
        '<style>text{font-family:Arial,Helvetica,sans-serif}</style>',
        svg_text(700, 54, "Speed of a European call option", 30, weight="bold"),
        svg_text(700, 88, "Black–Scholes     K = 100     r = 1%     d = 0%     σ = 35%", 18),
    ]

    # Draw the colored triangular mesh, far corner first for correct occlusion.
    for j in range(TAU_STEPS - 2, -1, -1):
        for i in range(S_STEPS - 2, -1, -1):
            u0, u1 = j / (TAU_STEPS - 1), (j + 1) / (TAU_STEPS - 1)
            v0, v1 = i / (S_STEPS - 1), (i + 1) / (S_STEPS - 1)
            cells = [
                ([(u0, v0, values[i][j]), (u1, v0, values[i][j + 1]), (u1, v1, values[i + 1][j + 1])]),
                ([(u0, v0, values[i][j]), (u1, v1, values[i + 1][j + 1]), (u0, v1, values[i + 1][j])]),
            ]
            for tri in cells:
                avg = sum(p[2] for p in tri) / 3.0
                coords = [project(*p, z_min, z_max) for p in tri]
                pts = " ".join("%.1f,%.1f" % p for p in coords)
                pieces.append('<polygon points="%s" fill="%s" stroke="none"/>' % (pts, speed_colour(avg, color_limit)))

    # Axes and sparse ticks, kept clean and without a background panel.
    axis = '#333b45'
    origin = project(0, 0, z_min, z_min, z_max)
    tau_end = project(1, 0, z_min, z_min, z_max)
    s_end = project(0, 1, z_min, z_min, z_max)
    top_end = project(0, 0, z_max, z_min, z_max)
    pieces.extend([
        '<g fill="none" stroke="%s" stroke-width="2">' % axis,
        '<path d="M %.1f %.1f L %.1f %.1f"/>' % (origin[0], origin[1], s_end[0], s_end[1]),
        '<path d="M %.1f %.1f L %.1f %.1f"/>' % (origin[0], origin[1], tau_end[0], tau_end[1]),
        '<path d="M %.1f %.1f L %.1f %.1f"/>' % (origin[0], origin[1], top_end[0], top_end[1]),
        '</g>',
    ])

    for tau in (0.05, 0.25, 0.50, 0.75, 1.00):
        u = (tau - TAU_MIN) / (TAU_MAX - TAU_MIN)
        x, y = project(u, 0, z_min, z_min, z_max)
        pieces.append('<path d="M %.1f %.1f l -2 9" stroke="%s" stroke-width="1.5"/>' % (x, y, axis))
        pieces.append(svg_text(x - 1, y + 29, "%.2f" % tau, 14))
    for s in (50, 75, 100, 125, 150):
        v = (s - S_MIN) / (S_MAX - S_MIN)
        x, y = project(0, v, z_min, z_min, z_max)
        pieces.append('<path d="M %.1f %.1f l -7 5" stroke="%s" stroke-width="1.5"/>' % (x, y, axis))
        pieces.append(svg_text(x - 24, y + 12, str(s), 15, anchor="end"))

    pieces.extend([
        svg_text(720, 780, "Time to maturity τ", 19, weight="bold"),
        svg_text(405, 675, "Asset price S", 18, weight="bold", rotate=-31),
        svg_text(282, 470, "Speed ∂Γ/∂S", 17, weight="bold", rotate=-90),
    ])

    # Compact diverging color key.
    bx, by, bw, bh = 1190, 255, 24, 300
    for k in range(100):
        val = color_limit * (1 - 2 * k / 99.0)
        y = by + bh * k / 100.0
        pieces.append('<rect x="%s" y="%.2f" width="%s" height="4" fill="%s"/>' % (bx, y, bw, speed_colour(val, color_limit)))
    pieces.append('<path d="M %s %s v %s" stroke="#333b45" stroke-width="1" fill="none"/>' % (bx + bw, by, bh))
    pieces.append(svg_text(bx + bw + 50, by + 7, "%.2g" % z_max, 13, anchor="start"))
    pieces.append(svg_text(bx + bw + 50, by + bh / 2 + 5, "0", 13, anchor="start"))
    pieces.append(svg_text(bx + bw + 50, by + bh, "%.2g" % z_min, 13, anchor="start"))
    pieces.append(svg_text(bx + 12, by - 16, "∂Γ/∂S", 16, weight="bold"))

    pieces.append('</svg>')
    return "\n".join(pieces), z_min, z_max


if __name__ == "__main__":
    svg, lower, upper = render_svg()
    OUTFILE.write_text(svg, encoding="utf-8")
    print("Wrote %s" % OUTFILE)
    print("Speed range: %.6g to %.6g" % (lower, upper))
