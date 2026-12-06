#!/usr/bin/env python3
"""Draw a transparent, perspective 3D PNG of Black–Scholes call speed.

This standalone implementation uses only the Python standard library. The
view follows the usual 3D surface-plot convention: a perspective surface,
light gray pane grids, and a viridis-style height scale.
"""

import math
import struct
import zlib
from pathlib import Path


# QuantLet ranges and parameters
S_MIN, S_MAX = 50.0, 150.0
TAU_MIN, TAU_MAX = 0.05, 1.0
STRIKE = 100.0
RATE = 0.01
DIVIDEND = 0.0
VOL = 0.35
S_STEPS = 61
TAU_STEPS = 61
# False reproduces the expression in the SFE R file. Set True to use dGamma/dS.
USE_ANALYTICAL_SPEED = False

WIDTH, HEIGHT = 1200, 960
OUTFILE = Path(__file__).with_name("SFEspeed_py.png")
PIXELS = bytearray(WIDTH * HEIGHT * 4)


def normal_pdf(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def call_speed(spot, tau):
    """Black–Scholes call speed, following the original QuantLet by default."""
    root_tau = math.sqrt(tau)
    d1 = (math.log(spot / STRIKE)
          + (RATE - DIVIDEND + 0.5 * VOL * VOL) * tau) / (VOL * root_tau)
    gamma = (math.exp(-DIVIDEND * tau) * normal_pdf(d1)
             / (spot * VOL * root_tau))
    quantlet_formula = -gamma / spot * (1.0 + d1 / VOL * root_tau)
    analytical_derivative = -gamma / spot * (1.0 + d1 / (VOL * root_tau))
    return analytical_derivative if USE_ANALYTICAL_SPEED else quantlet_formula


def blend_pixel(x, y, color):
    x, y = int(round(x)), int(round(y))
    if x < 0 or y < 0 or x >= WIDTH or y >= HEIGHT:
        return
    i = (y * WIDTH + x) * 4
    r, g, b, a = color
    old_a = PIXELS[i + 3]
    if a == 255 or old_a == 0:
        PIXELS[i:i + 4] = bytes((r, g, b, a))
        return
    out_a = min(255, a + old_a * (255 - a) // 255)
    if out_a == 0:
        return
    for k, src in enumerate((r, g, b)):
        dst = PIXELS[i + k]
        PIXELS[i + k] = min(255, (src * a + dst * old_a * (255 - a) // 255) // out_a)
    PIXELS[i + 3] = out_a


def draw_line(p0, p1, color, width=1):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    n = max(1, int(max(abs(dx), abs(dy))))
    radius = max(0, width // 2)
    for k in range(n + 1):
        x = x0 + dx * k / n
        y = y0 + dy * k / n
        for oy in range(-radius, radius + 1):
            for ox in range(-radius, radius + 1):
                blend_pixel(x + ox, y + oy, color)


def fill_polygon(points, color):
    """Even-odd scanline fill for a small projected polygon."""
    ymin = max(0, int(math.floor(min(p[1] for p in points))))
    ymax = min(HEIGHT - 1, int(math.ceil(max(p[1] for p in points))))
    n = len(points)
    for y in range(ymin, ymax + 1):
        scan_y = y + 0.5
        crossings = []
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= scan_y < y2) or (y2 <= scan_y < y1):
                crossings.append(x1 + (scan_y - y1) * (x2 - x1) / (y2 - y1))
        crossings.sort()
        for i in range(0, len(crossings) - 1, 2):
            xlo = max(0, int(math.ceil(crossings[i] - 0.5)))
            xhi = min(WIDTH - 1, int(math.floor(crossings[i + 1] - 0.5)))
            for x in range(xlo, xhi + 1):
                blend_pixel(x, y, color)


def png_chunk(tag, data):
    body = tag + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xffffffff)


def save_png(path):
    rows = bytearray()
    stride = WIDTH * 4
    for y in range(HEIGHT):
        rows.append(0)
        start = y * stride
        rows.extend(PIXELS[start:start + stride])
    ihdr = struct.pack(">2I5B", WIDTH, HEIGHT, 8, 6, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n"
    data += png_chunk(b"IHDR", ihdr)
    data += png_chunk(b"IDAT", zlib.compress(bytes(rows), 7))
    data += png_chunk(b"IEND", b"")
    path.write_bytes(data)


# Standard viridis anchors, interpolated to color each surface facet by height.
VIRIDIS = [
    (68, 1, 84), (71, 44, 122), (59, 82, 139),
    (44, 113, 142), (33, 145, 140), (39, 173, 129),
    (92, 200, 99), (170, 220, 50), (253, 231, 37),
]


def surface_color(t):
    t = max(0.0, min(1.0, t)) * (len(VIRIDIS) - 1)
    j = min(len(VIRIDIS) - 2, int(t))
    f = t - j
    c0, c1 = VIRIDIS[j], VIRIDIS[j + 1]
    return tuple(int(c0[k] + f * (c1[k] - c0[k])) for k in range(3)) + (255,)


# Perspective camera: familiar slightly elevated, three-quarter 3D view.
AZIMUTH = math.radians(-48.0)
ELEVATION = math.radians(27.0)
VIEW = (math.cos(ELEVATION) * math.cos(AZIMUTH),
        math.cos(ELEVATION) * math.sin(AZIMUTH),
        math.sin(ELEVATION))
RIGHT = (-math.sin(AZIMUTH), math.cos(AZIMUTH), 0.0)
UP = (-math.sin(ELEVATION) * math.cos(AZIMUTH),
      -math.sin(ELEVATION) * math.sin(AZIMUTH), math.cos(ELEVATION))
CAMERA_DISTANCE = 3.25
FOCAL_LENGTH = 2.45
SCALE = 610.0
CENTER_X, CENTER_Y = 600.0, 530.0


def project(x, y, z):
    # x=time, y=asset price, z=normalized option speed
    p = (x - 0.5, y - 0.5, (z - 0.5) * 0.95)
    depth = CAMERA_DISTANCE - sum(p[k] * VIEW[k] for k in range(3))
    factor = FOCAL_LENGTH / depth
    sx = CENTER_X + SCALE * factor * sum(p[k] * RIGHT[k] for k in range(3))
    sy = CENTER_Y - SCALE * factor * sum(p[k] * UP[k] for k in range(3))
    return sx, sy, sum(p[k] * VIEW[k] for k in range(3))


def draw_backdrop():
    # Visible floor and two vertical panes, with a transparent canvas around them.
    floor = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    ywall = [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)]
    xwall = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]
    for pane in (floor, ywall, xwall):
        fill_polygon([project(*p)[:2] for p in pane], (245, 247, 248, 140))

    grid = (130, 136, 141, 175)
    edge = (88, 96, 102, 220)
    ticks = [i / 5.0 for i in range(6)]
    # Floor grid.
    for a in ticks:
        draw_line(project(a, 0, 0)[:2], project(a, 1, 0)[:2], grid, 2)
        draw_line(project(0, a, 0)[:2], project(1, a, 0)[:2], grid, 2)
    # Back and side wall grid.
    for a in ticks:
        draw_line(project(a, 0, 0)[:2], project(a, 0, 1)[:2], grid, 2)
        draw_line(project(0, 0, a)[:2], project(1, 0, a)[:2], grid, 2)
        draw_line(project(1, a, 0)[:2], project(1, a, 1)[:2], grid, 2)
        draw_line(project(1, 0, a)[:2], project(1, 1, a)[:2], grid, 2)
    # Cube frame.
    corners = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
               (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0),
                 (4, 5), (5, 6), (6, 7), (7, 4),
                 (0, 4), (1, 5), (2, 6), (3, 7)):
        draw_line(project(*corners[i])[:2], project(*corners[j])[:2], edge, 2)


def render_surface():
    spots = [S_MIN + (S_MAX - S_MIN) * i / (S_STEPS - 1) for i in range(S_STEPS)]
    taus = [TAU_MIN + (TAU_MAX - TAU_MIN) * j / (TAU_STEPS - 1) for j in range(TAU_STEPS)]
    values = [[call_speed(s, tau) for s in spots] for tau in taus]
    z_min = min(min(row) for row in values)
    z_max = max(max(row) for row in values)
    z_scale = z_max - z_min
    z_norm = [[(value - z_min) / z_scale for value in row] for row in values]

    faces = []
    for j in range(TAU_STEPS - 1):
        x0, x1 = j / (TAU_STEPS - 1), (j + 1) / (TAU_STEPS - 1)
        for i in range(S_STEPS - 1):
            y0, y1 = i / (S_STEPS - 1), (i + 1) / (S_STEPS - 1)
            a = (x0, y0, z_norm[j][i])
            b = (x1, y0, z_norm[j + 1][i])
            c = (x1, y1, z_norm[j + 1][i + 1])
            d = (x0, y1, z_norm[j][i + 1])
            for tri in ((a, b, c), (a, c, d)):
                projected = [project(*p) for p in tri]
                depth = sum(p[2] for p in projected) / 3.0
                height = sum(p[2] for p in tri) / 3.0
                faces.append((depth, tri, projected, height))

    # Painter's algorithm: far faces first, near faces last.
    faces.sort(key=lambda item: item[0])
    for _, tri, projected, height in faces:
        fill_polygon([p[:2] for p in projected], surface_color(height))

    # Fine surface mesh, as in the supplied reference image.
    mesh = (255, 255, 255, 58)
    for j in range(0, TAU_STEPS, 2):
        for i in range(S_STEPS - 1):
            draw_line(project(j / (TAU_STEPS - 1), i / (S_STEPS - 1), z_norm[j][i])[:2],
                      project(j / (TAU_STEPS - 1), (i + 1) / (S_STEPS - 1), z_norm[j][i + 1])[:2], mesh, 1)
    for i in range(0, S_STEPS, 2):
        for j in range(TAU_STEPS - 1):
            draw_line(project(j / (TAU_STEPS - 1), i / (S_STEPS - 1), z_norm[j][i])[:2],
                      project((j + 1) / (TAU_STEPS - 1), i / (S_STEPS - 1), z_norm[j + 1][i])[:2], mesh, 1)
    return z_min, z_max


def main():
    draw_backdrop()
    low, high = render_surface()
    save_png(OUTFILE)
    print("Wrote %s" % OUTFILE)
    print("Speed range: %.6g to %.6g" % (low, high))


if __name__ == "__main__":
    main()
