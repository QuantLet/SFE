#!/usr/bin/env python3
"""Draw a transparent-background 3D PNG of Black–Scholes call speed.

This standalone implementation uses only the Python standard library. It
keeps the exterior transparent and draws the plot box with white panes, light
gray grids, and a viridis-style height scale.
"""

import math
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path


# Edit these ranges to change the plotted spot-price and maturity windows.
SPOT_RANGE = (50.0, 150.0)
TAU_RANGE = (0.05, 1.0)
S_MIN, S_MAX = SPOT_RANGE
TAU_MIN, TAU_MAX = TAU_RANGE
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
MOVIE_OUTFILE = Path(__file__).with_name("SFEspeed_turning.gif")
MOVIE_ENCODER = Path(__file__).with_name("SFEspeed_movie_encoder.swift")
MOVIE_FRAMES = 36
MOVIE_FPS = 12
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


# Compact 5-by-7 lettering keeps the figure self-contained (standard library only).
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
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


def draw_text(x, y, text, color=(43, 51, 57, 255), scale=2, centered=False):
    text = text.upper()
    char_step = 6 * scale
    if centered:
        x -= (len(text) * char_step - scale) / 2
    for index, character in enumerate(text):
        glyph = FONT.get(character, FONT[" "])
        for row, pattern in enumerate(glyph):
            for col, bit in enumerate(pattern):
                if bit == "1":
                    x0 = int(round(x + index * char_step + col * scale))
                    y0 = int(round(y + row * scale))
                    for dy in range(scale):
                        for dx in range(scale):
                            blend_pixel(x0 + dx, y0 + dy, color)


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
AZIMUTH = math.radians(160.0)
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
CENTER_X, CENTER_Y = 600.0, 400.0


def project(x, y, z):
    # x=time, y=asset price, z=normalized option speed
    p = (x - 0.5, y - 0.5, (z - 0.5) * 0.95)
    depth = CAMERA_DISTANCE - sum(p[k] * VIEW[k] for k in range(3))
    factor = FOCAL_LENGTH / depth
    sx = CENTER_X + SCALE * factor * sum(p[k] * RIGHT[k] for k in range(3))
    sy = CENTER_Y - SCALE * factor * sum(p[k] * UP[k] for k in range(3))
    return sx, sy, sum(p[k] * VIEW[k] for k in range(3))


def draw_backdrop():
    # Opaque light panes make the plot box readable; the canvas outside stays
    # transparent. Select the two walls facing the current camera.
    pane = (250, 250, 250, 255)
    grid = (145, 145, 145, 225)
    edge = (105, 105, 105, 255)
    ticks = [i / 5.0 for i in range(6)]
    x_wall = 0.0 if VIEW[0] < 0 else 1.0
    y_wall = 0.0 if VIEW[1] < 0 else 1.0

    fill_polygon([project(0, 0, 0)[:2], project(1, 0, 0)[:2],
                  project(1, 1, 0)[:2], project(0, 1, 0)[:2]], pane)
    for wall_x in (0.0, 1.0):
        fill_polygon([project(wall_x, 0, 0)[:2], project(wall_x, 1, 0)[:2],
                      project(wall_x, 1, 1)[:2], project(wall_x, 0, 1)[:2]], pane)
    for wall_y in (0.0, 1.0):
        fill_polygon([project(0, wall_y, 0)[:2], project(1, wall_y, 0)[:2],
                      project(1, wall_y, 1)[:2], project(0, wall_y, 1)[:2]], pane)

    # Floor grid.
    for a in ticks:
        draw_line(project(a, 0, 0)[:2], project(a, 1, 0)[:2], grid, 2)
        draw_line(project(0, a, 0)[:2], project(1, a, 0)[:2], grid, 2)
    # Camera-facing side walls.
    for a in ticks:
        draw_line(project(x_wall, a, 0)[:2], project(x_wall, a, 1)[:2], grid, 2)
        draw_line(project(x_wall, 0, a)[:2], project(x_wall, 1, a)[:2], grid, 2)
        draw_line(project(a, y_wall, 0)[:2], project(a, y_wall, 1)[:2], grid, 2)
        draw_line(project(0, y_wall, a)[:2], project(1, y_wall, a)[:2], grid, 2)
    # Cube frame.
    corners = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
               (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0),
                 (4, 5), (5, 6), (6, 7), (7, 4),
                 (0, 4), (1, 5), (2, 6), (3, 7)):
        draw_line(project(*corners[i])[:2], project(*corners[j])[:2], edge, 2)


def draw_axes(include_titles=True):
    """Add numeric spot and maturity scales along the two floor axes."""
    ink = (43, 51, 57, 255)
    tick_ink = (57, 65, 71, 240)
    fractions = [i / 5.0 for i in range(6)]
    x_wall = 0.0 if VIEW[0] < 0 else 1.0
    y_wall = 0.0 if VIEW[1] < 0 else 1.0

    # Put scales on the two floor edges facing the camera.
    tau_start = project(0, y_wall, 0)[:2]
    tau_end = project(1, y_wall, 0)[:2]
    dx, dy = tau_end[0] - tau_start[0], tau_end[1] - tau_start[1]
    length = math.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    midpoint = ((tau_start[0] + tau_end[0]) / 2,
                (tau_start[1] + tau_end[1]) / 2)
    center = project(0.5, 0.5, 0)[:2]
    if (center[0] - midpoint[0]) * nx + (center[1] - midpoint[1]) * ny > 0:
        nx, ny = -nx, -ny
    for fraction in fractions:
        value = TAU_MIN + fraction * (TAU_MAX - TAU_MIN)
        px, py = project(fraction, y_wall, 0)[:2]
        draw_line((px - 4 * nx, py - 4 * ny), (px + 4 * nx, py + 4 * ny), tick_ink, 2)
        draw_text(px + 16 * nx, py + 16 * ny - 7, "%.2f" % value,
                  color=ink, centered=True)
    tau_midpoint, tau_nx, tau_ny = midpoint, nx, ny

    spot_start = project(x_wall, 0, 0)[:2]
    spot_end = project(x_wall, 1, 0)[:2]
    dx, dy = spot_end[0] - spot_start[0], spot_end[1] - spot_start[1]
    length = math.hypot(dx, dy)
    nx, ny = dy / length, -dx / length
    midpoint = ((spot_start[0] + spot_end[0]) / 2,
                (spot_start[1] + spot_end[1]) / 2)
    if (center[0] - midpoint[0]) * nx + (center[1] - midpoint[1]) * ny > 0:
        nx, ny = -nx, -ny
    for fraction in fractions:
        value = S_MIN + fraction * (S_MAX - S_MIN)
        px, py = project(x_wall, fraction, 0)[:2]
        draw_line((px - 4 * nx, py - 4 * ny), (px + 4 * nx, py + 4 * ny), tick_ink, 2)
        draw_text(px + 16 * nx, py + 16 * ny - 7, "%g" % value,
                  color=ink, centered=True)

    if include_titles:
        draw_text(300, 815, "TAU", color=ink, scale=3, centered=True)
        draw_text(690, 870, "SPOT S", color=ink, scale=3, centered=True)


def render_surface():
    spots = [S_MIN + (S_MAX - S_MIN) * i / (S_STEPS - 1) for i in range(S_STEPS)]
    taus = [TAU_MIN + (TAU_MAX - TAU_MIN) * j / (TAU_STEPS - 1) for j in range(TAU_STEPS)]
    values = [[call_speed(s, tau) for s in spots] for tau in taus]
    z_min = min(min(row) for row in values)
    z_max = max(max(row) for row in values)
    z_scale = z_max - z_min
    # Compress mid-to-high values so the upper region reads as a broad plateau,
    # while retaining the deep, narrow minimum seen in the source plot.
    z_norm = [[((value - z_min) / z_scale) ** 0.5 for value in row]
              for row in values]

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


def set_camera(azimuth_degrees):
    global AZIMUTH, VIEW, RIGHT, UP
    AZIMUTH = math.radians(azimuth_degrees)
    VIEW = (math.cos(ELEVATION) * math.cos(AZIMUTH),
            math.cos(ELEVATION) * math.sin(AZIMUTH), math.sin(ELEVATION))
    RIGHT = (-math.sin(AZIMUTH), math.cos(AZIMUTH), 0.0)
    UP = (-math.sin(ELEVATION) * math.cos(AZIMUTH),
          -math.sin(ELEVATION) * math.sin(AZIMUTH), math.cos(ELEVATION))


def render_frame(path, azimuth_degrees, include_titles=True):
    global PIXELS
    PIXELS = bytearray(WIDTH * HEIGHT * 4)
    set_camera(azimuth_degrees)
    draw_backdrop()
    low, high = render_surface()
    draw_axes(include_titles=include_titles)
    save_png(path)
    return low, high


def render_turning_movie():
    global WIDTH, HEIGHT, SCALE, CENTER_X, CENTER_Y
    saved_layout = (WIDTH, HEIGHT, SCALE, CENTER_X, CENTER_Y)
    WIDTH, HEIGHT, SCALE, CENTER_X, CENTER_Y = 480, 384, 240.0, 240.0, 210.0
    if not MOVIE_ENCODER.exists():
        raise FileNotFoundError("Movie encoder helper is missing: %s" % MOVIE_ENCODER)
    with tempfile.TemporaryDirectory(prefix="sfespeed_frames_") as temporary:
        frame_dir = Path(temporary)
        for i in range(MOVIE_FRAMES):
            angle = 160.0 + 360.0 * i / MOVIE_FRAMES
            frame_path = frame_dir / ("frame_%03d.png" % i)
            render_frame(frame_path, angle, include_titles=False)
            print("Rendered transparent rotation frame %d/%d" % (i + 1, MOVIE_FRAMES))
        module_cache = frame_dir / "swift_module_cache"
        module_cache.mkdir()
        subprocess.run(["swift", "-module-cache-path", str(module_cache),
                        str(MOVIE_ENCODER), str(frame_dir),
                        str(MOVIE_OUTFILE), str(MOVIE_FPS)], check=True)
    WIDTH, HEIGHT, SCALE, CENTER_X, CENTER_Y = saved_layout


def main():
    low, high = render_frame(OUTFILE, 160.0, include_titles=True)
    print("Wrote %s" % OUTFILE)
    print("Speed range: %.6g to %.6g" % (low, high))
    render_turning_movie()
    print("Wrote transparent animated GIF %s" % MOVIE_OUTFILE)


if __name__ == "__main__":
    main()
