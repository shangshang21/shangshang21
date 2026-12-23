"""Print a cover from a signed vorticity snapshot. Decorative marks are not measurements."""

import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 2048, 850
rng = np.random.default_rng(21)
field = np.fromfile(Path(sys.argv[1]) / "b.bin", np.float32).reshape(96, 144, 384)[34]
z = np.asarray(Image.fromarray(field).resize((W, 768), Image.Resampling.BICUBIC))
z = np.pad(z, ((41, 41), (0, 0)), mode="edge")
y, x = np.mgrid[:H, :W].astype("f")
dx = x - 258
dy = y - 422
r = np.hypot(dx, dy)
theta = np.arctan2(dy, dx)


def noise(w, h):
    return np.asarray(
        Image.fromarray(rng.normal(size=(h, w)).astype("f")).resize(
            (W, H), Image.Resampling.BICUBIC
        )
    )


grain = noise(W, H)
paper = grain * 3.7 + noise(32, 20) * 2.2 + noise(550, 32) * 1.7
cloud = noise(18, 8)


def rgb(s):
    return np.array(list(bytes.fromhex(s)), dtype="f")


ink = rgb("091729")
cream = rgb("ffebc1")
gold = rgb("f2c57e")


def mix(a, b, f):
    return a + (b - a) * np.clip(f, 0, 1)[:, :, None]


def stroke(v, w=1.0):
    return np.clip(w + 0.48 - abs(v), 0, 1)


def wave(v):
    return abs((v + 0.5) % 1 - 0.5)


q = np.abs(z)
dust = noise(540, 220)
A = mix(ink, rgb("1d3546"), 0.12 + cloud * 0.05 + (1 - r / 1000) * 0.35)
# Celestial engraving in the background
for rad in [128, 160, 164, 244, 345, 352, 515, 698, 702, 940, 1190, 1470]:
    A = mix(A, gold, stroke(r - rad, 0.55) * (0.45 + 0.12 * cloud))
A = mix(
    A,
    gold,
    stroke(wave(theta * 180 / np.pi) * r * 0.017, 1)
    * (abs(r - 345) < (9 + 12 * (wave(theta * 36 / np.pi) < 0.06)))
    * 0.52,
)
A = mix(A, cream, (grain > 2.99) * 0.84)
# Contour hatching. The lines bend with the measured field.
u = np.log1p(6 * q)
taper = np.clip((q - 0.006) * 16, 0, 1)
A = mix(
    A,
    np.where((z > 0)[:, :, None], rgb("b6321c"), rgb("177584")),
    np.clip(u * 0.56, 0, 0.87),
)
direction = np.sign(z)
phase = (y - 422) / 9 + direction * (u * 13) + 0.35 * cloud + 0.06 * dust
spacing = np.hypot(*np.gradient(phase))
hatch = stroke(wave(phase) / np.maximum(spacing, 0.02), 0.65)
A = mix(
    A, np.where((z > 0)[:, :, None], rgb("ff8d42"), rgb("59b3bf")), hatch * taper * 0.72
)
# Banked line weights and a second, finer offset pass
p = 1.85 * u**1.45 + 1.6 * u + 0.009 * dust + 0.023 * cloud
width = np.maximum(0.0005, np.hypot(*np.gradient(p)))
for shift, weight, strength in [(0, 1.55, 0.98), (0.17, 0.65, 0.72), (0.3, 0.55, 0.38)]:
    f = (
        stroke(wave(p + shift) / width, weight)
        * np.clip((q - 0.012) * 20, 0, 1)
        * np.clip((0.22 - width) * 9, 0, 1)
    )
    A = mix(
        A, np.where((z > 0)[:, :, None], rgb("ffbe70"), rgb("a3e0d5")), f * strength
    )
A = mix(
    A,
    cream,
    stroke(wave(3 * u) / np.maximum(0.001, np.hypot(*np.gradient(3 * u))), 1.7)
    * taper
    * 0.96,
)
A = mix(A, cream, np.clip((u - 2.5) * 0.67, 0, 0.85))
# The cylinder is a vermilion sun.
A = mix(A, ink, stroke(r - 71, 5))
A = mix(A, cream, stroke(r - 70, 1.5))
A = mix(
    A,
    mix(rgb("ff5525"), rgb("ffa43c"), np.clip(-dy / 65, 0, 1) ** 2),
    np.clip(64 - r, 0, 1),
)
for row in range(14, 65, 6):
    A = mix(A, ink, stroke(dy - row, 0.4 + row * 0.012) * (r < 65) * 0.48)
A = mix(A, ink, np.clip((155 - y) / 80, 0, 1) * 0.76 * np.clip((1000 - x) / 400, 0, 1))
A = mix(A, ink, np.clip((y - 685) / 100, 0, 1) * 0.88)
out = Image.fromarray(np.clip(A + paper[:, :, None], 0, 255).astype("uint8"))
d = ImageDraw.Draw(out)


def font(size, n=0):
    choices = [
        ["/System/Library/Fonts/Menlo.ttc", "DejaVuSansMono.ttf"],
        ["/System/Library/Fonts/Supplemental/Georgia Italic.ttf", "DejaVuSerif.ttf"],
        [
            "/System/Library/Fonts/Supplemental/Songti.ttc",
            "/System/Library/Fonts/PingFang.ttc",
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
        ],
    ]
    for f in choices[n]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def text(x, y, s, size, n=0, fill="#ffebc1", anchor="lm"):
    d.text((x, y), s, font=font(size, n), fill=fill, anchor=anchor)


text(70, 100, "涡 街", 96, 2)
d.line((326, 56, 326, 144), fill="#dfb270", width=2)
text(368, 103, "Vortex Street", 72, 1)
text(72, 783, "01    /    FLOW STUDIES", 26)
text(982, 783, "D2Q9    +    C++    /    Re 100", 26, 0, "#c2d9d4", "mm")
text(1878, 783, "进入观察台", 34, 2, "#ffebc1", "rm")
d.line((1914, 782, 1980, 782), fill="#ff7a42", width=4)
d.line((1963, 765, 1980, 782, 1963, 799), fill="#ff7a42", width=4)
out.save(sys.argv[2], quality=93, subsampling=0, optimize=True)
