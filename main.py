# THE WORLD TODAY - front page for Saturday, 5 December 2026.
# A code-drawn newspaper front page: six verified stories from 5 Dec 2026.
# Python 3.13, standard library only (os, struct, zlib). No network, no fonts,
# no images: every pixel is computed below, so the output is deterministic.
# Writes a 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png
# (or /output/entry.png when the variable is unset).
import os
import struct
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
PAPER = (246, 241, 229)
PANEL = (255, 253, 246)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
NAVY2 = (31, 52, 92)
GOLD = (201, 162, 39)
GOLDL = (232, 196, 82)
CREAM = (250, 244, 224)
RED = (179, 38, 30)
REDL = (214, 69, 55)
BLUE = (31, 78, 121)
GREEN = (46, 125, 50)
TEAL = (0, 105, 92)
ORANGE = (230, 81, 0)
AMBER = (245, 158, 11)
GREY = (90, 90, 90)
LIGHTGREY = (220, 214, 200)
SKY = (135, 178, 214)
NIGHT = (18, 26, 48)
FIRE = (242, 140, 40)
FIRE2 = (255, 201, 60)
WHITE = (255, 255, 255)
STEEL = (120, 134, 158)
GRASS = (74, 124, 60)
MAROON = (138, 21, 56)

# ---------------------------------------------------------------- canvas
px = bytearray(W * H * 3)


def fill(c):
    for i in range(W * H):
        px[i * 3] = c[0]
        px[i * 3 + 1] = c[1]
        px[i * 3 + 2] = c[2]


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i] = c[0]
        px[i + 1] = c[1]
        px[i + 2] = c[2]


def rect(x, y, w, h, c):
    for j in range(y, y + h):
        for i in range(x, x + w):
            set_px(i, j, c)


def hline(x0, x1, y, c):
    for i in range(x0, x1 + 1):
        set_px(i, y, c)


def vline(x, y0, y1, c):
    for j in range(y0, y1 + 1):
        set_px(x, j, c)


def line(x0, y0, x1, y1, c):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    x, y = x0, y0
    while True:
        set_px(x, y, c)
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x += sx
        if e2 <= dx:
            err += dx
            y += sy


def thick_line(x0, y0, x1, y1, t, c):
    for k in range(t):
        line(x0, y0 + k, x1, y1 + k, c)


def circle(cx, cy, r, c):
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if x * x + y * y <= r * r:
                set_px(cx + x, cy + y, c)


def ring(cx, cy, r, c):
    for a in range(360):
        t = a * 3.141592653589793 / 180.0
        set_px(round(cx + r * __import__("math").cos(t)),
               round(cy + r * __import__("math").sin(t)), c)


def tri(x0, y0, x1, y1, x2, y2, c):
    min_x = min(x0, x1, x2)
    max_x = max(x0, x1, x2)
    min_y = min(y0, y1, y2)
    max_y = max(y0, y1, y2)
    d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
    if d == 0:
        return
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            cc = 1 - a - b
            if a >= 0 and b >= 0 and cc >= 0:
                set_px(x, y, c)


def burst(cx, cy, r1, r2, c):
    import math
    for k in range(16):
        a0 = k * math.pi / 8
        a1 = (k + 1) * math.pi / 8
        r_a = r1 if k % 2 == 0 else r2
        r_b = r2 if k % 2 == 0 else r1
        tri(cx, cy,
            round(cx + r_a * math.cos(a0)), round(cy + r_a * math.sin(a0)),
            round(cx + r_b * math.cos(a1)), round(cy + r_b * math.sin(a1)), c)


def outline_rect(x, y, w, h, t, c):
    rect(x, y, w, t, c)
    rect(x, y + h - t, w, t, c)
    rect(x, y, t, h, c)
    rect(x + w - t, y, t, h, c)


# ---------------------------------------------------------------- PNG out
def _chunk(typ, data):
    return (struct.pack(">I", len(data)) + typ + data +
            struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF))


def encode_png():
    sig = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw += px[y * W * 3:(y + 1) * W * 3]
    idat = zlib.compress(bytes(raw), 9)
    return sig + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 strings of 5 characters, "#" = ink, "." = blank.
# Hand-written from the standard 5x7 letterforms; uppercase only so every
# headline renders in the same newspaper voice.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}
BLANK = ("00000", "00000", "00000", "00000", "00000", "00000", "00000")


def glyph(ch):
    return FONT.get(ch, BLANK)


# One character cell is 6 units wide (5 glyph + 1 gap), 7 tall.
def text_width(s, scale):
    if not s:
        return 0
    return len(s) * 6 * scale - scale


def draw_text(s, x, y, scale, c):
    cx = x
    for ch in s:
        g = glyph(ch)
        for r in range(7):
            row = g[r]
            for b in range(5):
                if row[b] == "1":
                    rect(cx + b * scale, y + r * scale, scale, scale, c)
        cx += 6 * scale


def draw_text_centered(s, cx, y, scale, c):
    draw_text(s, cx - text_width(s, scale) // 2, y, scale, c)


# Greedy word wrap. Returns lines that all fit max_w. Any word longer than
# max_w is hard-cut, never allowed to overflow.
def wrap_text(s, max_w, scale):
    max_chars = max(1, (max_w + scale) // (6 * scale))
    words = s.split(" ")
    lines = []
    cur = ""
    for w in words:
        word = w[:max_chars] if len(w) > max_chars else w
        nxt = word if cur == "" else cur + " " + word
        if len(nxt) <= max_chars:
            cur = nxt
        else:
            if cur != "":
                lines.append(cur)
            cur = word
    if cur != "":
        lines.append(cur)
    return lines


# Draw wrapped text inside a box. Lines beyond max_lines are dropped and the
# last kept line gains "..." - text is never clipped silently mid-glyph.
def draw_block(s, x, y, max_w, scale, c, line_h, max_lines):
    all_lines = wrap_text(s, max_w, scale)
    lines = all_lines[:max_lines]
    for i, t in enumerate(lines):
        if i == max_lines - 1 and len(all_lines) > max_lines:
            t = t[:max(0, len(t) - 3)] + "..."
        draw_text(t, x, y + i * line_h, scale, c)
    return y + len(lines) * line_h


# ---------------------------------------------------------------- layout
def kicker(x, y, w, bg, text):
    rect(x, y, w, 26, bg)
    draw_text(text, x + 14, y + 6, 2, WHITE)


def panel_frame(x, y, w, h):
    rect(x, y, w, h, PANEL)
    outline_rect(x, y, w, h, 2, NAVY)


# ---------------------------------------------------------------- art
# Lead art: Fort Hood at 1 pm - flag, clock tower showing 1:00, gate sign.
def draw_fort_hood(x0, y0, w, h):
    rect(x0, y0, w, h, SKY)
    # sun
    circle(x0 + w - 34, y0 + 26, 16, FIRE2)
    ring(x0 + w - 34, y0 + 26, 16, GOLD)
    # distant barracks block
    rect(x0 + 20, y0 + 118, 110, 54, NAVY2)
    for k in range(4):
        rect(x0 + 32 + k * 24, y0 + 130, 12, 12, GOLDL)
    rect(x0 + 20, y0 + 118, 110, 4, GOLD)
    # flag pole + US flag
    vline(x0 + 158, y0 + 30, y0 + 172, INK)
    for s in range(7):
        rect(x0 + 162, y0 + 30 + s * 6, 52, 6, RED if s % 2 == 0 else WHITE)
    rect(x0 + 162, y0 + 30, 24, 18, BLUE)
    for r in range(3):
        for cc in range(4):
            rect(x0 + 165 + cc * 6, y0 + 33 + r * 6, 2, 2, WHITE)
    # clock tower: shows 1:00
    tx, ty = x0 + 232, y0 + 52
    rect(tx, ty, 56, h - 52 - 40, NAVY)
    tri(tx - 6, ty, tx + 62, ty, tx + 28, ty - 18, RED)
    circle(tx + 28, ty + 34, 22, WHITE)
    ring(tx + 28, ty + 34, 22, INK)
    # hands: minute hand up (12), hour hand to 1
    vline(tx + 28, ty + 34 - 16, ty + 34, INK)
    line(tx + 28, ty + 34, tx + 28 + 9, ty + 34 - 12, INK)
    set_px(tx + 28, ty + 34, RED)
    # gate sign
    rect(x0 + 16, y0 + h - 62, 120, 20, WHITE)
    outline_rect(x0 + 16, y0 + h - 62, 120, 20, 2, INK)
    draw_text("FORT HOOD", x0 + 22, y0 + h - 57, 1, INK)
    # ground + road
    rect(x0, y0 + h - 40, w, 40, GRASS)
    rect(x0, y0 + h - 40, w, 3, GOLD)
    rect(x0, y0 + h - 18, w, 18, (120, 120, 120))
    for k in range(6):
        rect(x0 + 20 + k * 52, y0 + h - 10, 26, 2, WHITE)


# Bitcoin: a falling chart breaks the dashed $50,000 line; gold coin.
def draw_bitcoin(x0, y0, w, h):
    rect(x0, y0, w, h, NIGHT)
    # dashed $50,000 line
    ly = y0 + 40
    for k in range(0, w - 90, 14):
        rect(x0 + k, ly, 8, 2, GOLD)
    draw_text("$50,000", x0 + 6, ly - 14, 1, GOLDL)
    # falling chart
    pts = [(20, 12), (90, 20), (150, 16), (210, 32), (270, 28), (330, 50), (378, 58)]
    for a, b in zip(pts, pts[1:]):
        thick_line(x0 + a[0], y0 + a[1], x0 + b[0], y0 + b[1], 3, REDL)
    # arrowhead at the end
    tri(x0 + 378, y0 + 58, x0 + 366, y0 + 50, x0 + 366, y0 + 66, REDL)
    # gold coin, top right
    cx, cy = x0 + w - 42, y0 + 24
    circle(cx, cy, 20, GOLD)
    ring(cx, cy, 20, GOLDL)
    ring(cx, cy, 15, NAVY)
    draw_text("B", cx - 5, cy - 7, 2, NAVY)
    draw_text("LOW $49,300", x0 + 8, y0 + h - 12, 1, WHITE)


# Bolton: courthouse with columns, pediment and a flag.
def draw_bolton(x0, y0, w, h):
    rect(x0, y0, w, h, CREAM)
    # steps
    rect(x0 + 60, y0 + h - 14, 300, 6, LIGHTGREY)
    rect(x0 + 70, y0 + h - 20, 280, 6, LIGHTGREY)
    # columns
    for k in range(5):
        cx = x0 + 92 + k * 62
        rect(cx, y0 + 30, 14, h - 50, WHITE)
        outline_rect(cx, y0 + 30, 14, h - 50, 1, GREY)
        rect(cx - 3, y0 + 26, 20, 4, GREY)
        rect(cx - 3, y0 + h - 24, 20, 4, GREY)
    # entablature + pediment (apex kept inside the art area)
    rect(x0 + 60, y0 + 20, 300, 6, NAVY2)
    tri(x0 + 60, y0 + 20, x0 + 360, y0 + 20, x0 + 210, y0 + 4, NAVY2)
    circle(x0 + 210, y0 + 12, 5, GOLD)
    # door
    rect(x0 + 196, y0 + h - 34, 28, 14, NAVY)


# Vance: White House with two small flags - Qatar and the UAE.
def draw_vance(x0, y0, w, h):
    rect(x0, y0, w, h, CREAM)
    # Qatar flag (maroon, white serrated band) on the left pole
    vline(x0 + 22, y0 + 12, y0 + 56, INK)
    rect(x0 + 24, y0 + 12, 30, 16, MAROON)
    for k in range(4):
        tri(x0 + 24, y0 + 12 + k * 4, x0 + 24, y0 + 16 + k * 4,
            x0 + 32, y0 + 14 + k * 4, WHITE)
    # UAE flag (red band + green/white/black stripes) on the right pole
    vline(x0 + w - 24, y0 + 12, y0 + 56, INK)
    rect(x0 + w - 56, y0 + 12, 30, 16, WHITE)
    rect(x0 + w - 56, y0 + 12, 8, 16, RED)
    rect(x0 + w - 48, y0 + 12, 22, 5, GREEN)
    rect(x0 + w - 48, y0 + 23, 22, 5, INK)
    # White House: centre block, dome, wings, columns
    rect(x0 + 62, y0 + 30, 162, h - 30 - 8, WHITE)
    outline_rect(x0 + 62, y0 + 30, 162, h - 30 - 8, 2, GREY)
    circle(x0 + 143, y0 + 30, 16, WHITE)
    ring(x0 + 143, y0 + 30, 16, GREY)
    ring(x0 + 143, y0 + 30, 12, GREY)
    rect(x0 + 127, y0 + 30, 32, 6, WHITE)
    rect(x0 + 141, y0 + 12, 4, 6, GREY)
    for k in range(4):
        rect(x0 + 84 + k * 34, y0 + 40, 8, h - 40 - 14, LIGHTGREY)
        outline_rect(x0 + 84 + k * 34, y0 + 40, 8, h - 40 - 14, 1, GREY)
    rect(x0 + 138, y0 + h - 22, 10, 14, NAVY)
    # lawn
    rect(x0, y0 + h - 8, w, 8, GRASS)


# Chess: 8x8 board, king, queen, score.
def draw_chess(x0, y0, w, h):
    rect(x0, y0, w, h, PANEL)
    sq = 9
    bx, by = x0 + 10, y0 + 4
    for r in range(8):
        for c in range(8):
            rect(bx + c * sq, by + r * sq, sq, sq,
                 CREAM if (r + c) % 2 == 0 else INK)
    outline_rect(bx, by, 72, 72, 2, INK)
    # king (white with a dark outline, so it reads on the cream panel)
    kx, ky = bx + 96, by + 8
    rect(kx - 2, ky, 4, 12, INK)       # cross stem
    rect(kx - 6, ky + 4, 12, 4, INK)   # cross bar
    ring(kx, ky + 20, 9, INK)
    circle(kx, ky + 20, 8, WHITE)
    line(kx - 11, ky + 42, kx, ky + 26, INK)
    line(kx + 11, ky + 42, kx, ky + 26, INK)
    tri(kx - 11, ky + 42, kx + 11, ky + 42, kx, ky + 26, WHITE)
    rect(kx - 13, ky + 42, 26, 6, WHITE)
    outline_rect(kx - 13, ky + 42, 26, 6, 1, INK)
    # queen (black)
    qx, qy = bx + 140, by + 8
    tri(qx - 10, qy + 12, qx - 4, qy, qx, qy + 10, INK)
    tri(qx - 4, qy, qx + 4, qy, qx, qy + 10, INK)
    tri(qx + 4, qy, qx + 10, qy + 12, qx, qy + 10, INK)
    circle(qx, qy + 20, 9, INK)
    tri(qx - 11, qy + 42, qx + 11, qy + 42, qx, qy + 26, INK)
    rect(qx - 13, qy + 42, 26, 6, INK)
    # score
    draw_text("5.5-3.5", x0 + w - 92, y0 + 30, 2, NAVY)
    draw_text("SINDAROV", x0 + w - 92, y0 + 52, 1, GREY)


# Jobs: bars around a zero line, one big red drop, down arrow.
def draw_jobs(x0, y0, w, h):
    rect(x0, y0, w, h, PANEL)
    zy = y0 + 44  # zero line
    rect(x0, zy, w, 2, GREY)
    bars = [(18, -10, GREEN), (58, -14, GREEN), (98, -6, GREY),
            (138, 26, RED), (178, 18, RED)]
    for bx, bh, c in bars:
        if bh < 0:
            rect(x0 + bx, zy + bh, 22, -bh, c)
        else:
            rect(x0 + bx, zy + 2, 22, bh, c)
    # down arrow across the bars
    thick_line(x0 + 12, y0 + 12, x0 + 200, y0 + 66, 3, RED)
    tri(x0 + 200, y0 + 66, x0 + 186, y0 + 58, x0 + 188, y0 + 74, RED)
    draw_text("-6,000", x0 + w - 80, y0 + 8, 2, RED)
    draw_text("JOBS", x0 + w - 80, y0 + 30, 1, GREY)


# ---------------------------------------------------------------- page
def build():
    fill(PAPER)

    # Masthead
    rect(24, 24, 976, 124, NAVY)
    rect(24, 24, 976, 4, GOLD)
    draw_text_centered("THE WORLD TODAY", 512, 40, 6, PAPER)
    draw_text_centered("SATURDAY 5 DECEMBER 2026", 512, 96, 3, GOLDL)
    draw_text_centered("SIX STORIES FROM ONE DAY OF WORLD NEWS", 512, 124, 2, WHITE)
    rect(24, 148, 976, 3, GOLD)

    # ---- Lead: Fort Hood
    panel_frame(24, 160, 976, 264)
    kicker(24, 160, 976, NAVY, "LEAD - UNITED STATES - JUSTICE")
    draw_block("FIRING SQUAD AT FORT HOOD TODAY",
               40, 200, 300, 3, INK, 30, 3)
    rect(40, 292, 600, 3, GOLD)
    draw_block("SUPREME COURT CLEARS THE WAY FRIDAY. FIRST US MILITARY "
               "EXECUTION SINCE 1961, AND FIRST BY FIRING SQUAD SINCE 1945.",
               40, 304, 600, 2, INK, 22, 4)
    rect(40, 384, 600, 2, LIGHTGREY)
    draw_text("HASAN KILLED 13 IN 2009. SET FOR 1 PM TODAY.", 40, 394, 2, GREY)
    draw_fort_hood(660, 196, 324, 212)

    # ---- Row 2: Bitcoin + Bolton
    panel_frame(24, 436, 476, 244)
    kicker(24, 436, 476, RED, "MARKETS - CRYPTOCURRENCY")
    draw_bitcoin(40, 470, 444, 78)
    draw_text("BITCOIN FALLS BELOW $50,000", 40, 560, 2, INK)
    draw_block("FIRST TIME SINCE AUGUST 2024. DOWN 60% FROM ITS PEAK ON "
               "QUANTUM FEARS.",
               40, 612, 444, 2, GREY, 22, 2)

    panel_frame(512, 436, 488, 244)
    kicker(512, 436, 488, BLUE, "UNITED STATES - COURTS")
    draw_bolton(528, 470, 456, 78)
    draw_text("BOLTON GETS SIX MONTHS IN PRISON", 528, 560, 2, INK)
    draw_block("EX-TRUMP ADVISER JAILED FOR CLASSIFIED NOTES. "
               "FINE $2.25 MILLION.",
               528, 612, 456, 2, GREY, 22, 2)

    # ---- Row 3: Vance, chess, jobs
    panel_frame(24, 692, 317, 264)
    kicker(24, 692, 317, TEAL, "UNITED STATES - DIPLOMACY")
    draw_vance(40, 726, 285, 84)
    draw_block("VANCE LINES UP GULF CHANNELS TO IRAN",
               40, 820, 285, 2, INK, 22, 2)
    draw_block("VP MET QATARI AND EMIRATI OFFICIALS TO ALIGN IRAN MESSAGES. "
               "NO DIRECT TALKS PLANNED.",
               40, 872, 285, 2, GREY, 20, 4)

    panel_frame(352, 692, 317, 264)
    kicker(352, 692, 317, NAVY2, "GENEVA - CHESS")
    draw_chess(368, 726, 285, 84)
    draw_block("GAME 9 DRAWN: SINDAROV LEADS 5.5-3.5",
               368, 820, 285, 2, INK, 22, 2)
    draw_block("THE CHALLENGER NEEDS 2 POINTS FROM 5 GAMES. "
               "TODAY IS A REST DAY.",
               368, 872, 285, 2, GREY, 20, 4)

    panel_frame(680, 692, 320, 264)
    kicker(680, 692, 320, GREEN, "UNITED STATES - ECONOMY")
    draw_jobs(696, 726, 288, 84)
    draw_block("US JOBS FALL BY 6,000 IN NOVEMBER",
               696, 820, 288, 2, INK, 22, 2)
    draw_block("UNEMPLOYMENT DIPS TO 4.0%. THE FED DECIDES ON RATES "
               "ON DECEMBER 9.",
               696, 872, 288, 2, GREY, 20, 4)

    # Footer
    draw_text_centered("SIX STORIES FROM SATURDAY 5 DECEMBER 2026 - VERIFIED "
                       "AGAINST REPORTING DATED 5 DECEMBER 2026.",
                       512, 968, 1, GREY)
    draw_text_centered("SOURCES: AP - WSJ - AXIOS - THE HINDU - BUREAU OF "
                       "LABOR STATISTICS - AL JAZEERA",
                       512, 984, 1, GREY)


# ---------------------------------------------------------------- run
build()
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.png"), "wb") as f:
    f.write(encode_png())
