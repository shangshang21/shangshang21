"""Vorticity plates and an approximately one-period, phase-sampled loop."""

from pathlib import Path
import sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from measure import read, measure

ROOT = Path(sys.argv[1])
DEST = Path(sys.argv[2])
DEST.mkdir(exist_ok=True, parents=True)
W = 1024
D = 64
X = 2 * D + 1
Y = 3 * D - 1
INK = "#142e3a"
PAPER = "#f6f3e9"
RED = "#c64024"
GREY = "#496669"
RULE = "#9eaaaa"


@lru_cache(None)
def font(size, style=0):
    variants = [
        ("/System/Library/Fonts/Menlo.ttc", "DejaVuSansMono.ttf"),
        (
            "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
            "DejaVuSerif-Italic.ttf",
            "DejaVuSerif.ttf",
        ),
        ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "DejaVuSans-Bold.ttf"),
    ]
    for f in variants[style]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def label(d, x, y, s, size=15, style=0, fill=INK, anchor="lm"):
    d.text((x, y), s, font=font(size, style), fill=fill, anchor=anchor)


# A diverging ramp. Saturation beyond +/-3. A fine line at each selected contour.
levels = [-3, -1.6, -0.85, -0.4, -0.14, -0.02, 0, 0.02, 0.14, 0.4, 0.85, 1.6, 3]
colors = "081d35 103e5a 157385 6ea6a6 c7d8ce f6f3e9 f6f3e9 f6f3e9 f1d2b4 f8965a e8552e b02621 601830"
rgb = np.array([list(bytes.fromhex(s)) for s in colors.split()])
values = np.linspace(-3, 3, 6001)
lut = np.stack(
    [np.interp(values, levels, channel) for channel in rgb.T], axis=-1
).astype("uint8")


def fields(name):
    a = np.fromfile(ROOT / (name + ".bin"), np.float32).reshape(96, 144, 384)
    assert np.isfinite(a).all()
    return a


def plate(w, re, probe=False):
    z = np.array(Image.fromarray(w).resize((W, 384), Image.Resampling.BICUBIC))
    base = lut[np.clip(np.rint(z * 1000 + 3000), 0, 6000).astype(int)]
    layer = np.abs(z)
    width = np.maximum(0.001, np.hypot(*np.gradient(layer)))
    dist = np.full_like(layer, 10)
    for level in [0.08, 0.15, 0.25, 0.4, 0.6, 0.85, 1.15, 1.5, 1.9, 2.4, 3]:
        dist = np.minimum(dist, np.abs(layer - level) / width)
    opacity = np.maximum(0, 1 - dist)[:, :, None] * 0.32
    line = np.where((layer > 0.8)[:, :, None], [255, 242, 213], [42, 58, 62])
    im = Image.fromarray((base * (1 - opacity) + line * opacity).astype("uint8"))
    d = ImageDraw.Draw(im)
    d.ellipse((X - 32, Y - 32, X + 32, Y + 32), INK, outline=PAPER, width=2)
    for y in [Y - 23, Y, Y + 23]:
        d.line((24, y, 69, y), fill=GREY, width=1)
        d.polygon([(71, y), (63, y - 3), (63, y + 3)], GREY)

    if probe:

        px = X + 4 * D
        d.ellipse((px - 7, Y - 7, px + 7, Y + 7), PAPER, outline=INK, width=2)
        d.ellipse((px - 3, Y - 3, px + 3, Y + 3), INK)
    panel = Image.new("RGB", (W, 508), PAPER)
    panel.paste(im, (0, 80))
    im = panel
    d = ImageDraw.Draw(im)
    label(d, 32, 39, "Vortex street" if probe else f"Re {re}", 40, 1)
    label(
        d,
        314 if probe else 222,
        43,
        "CYLINDER   /   Re 100" if probe else "CYLINDER   /   tU/D = 144",
        16,
        0,
        GREY,
    )
    label(d, 758, 40, "VORTICITY   /   " + chr(969) + "D/U", 15, 0, INK, "rm")
    im.paste(Image.fromarray(lut[::30][None, :, :]).resize((201, 10)), (789, 26))
    for j, s in enumerate(["-3", "0", "+3"]):
        label(d, 790 + 100 * j, 52, s, 14, 0, GREY, ["lm", "mm", "rm"][j])
    for row in (79, 464):
        d.line((0, row, W, row), RULE)
    for j in range(14):
        x = X + D * j
        d.line((x, 464, x, 473 if not j % 2 else 469), GREY)
        if not j % 2:
            label(d, x, 488, str(j), 15, 0, GREY, "mm")
    label(d, 990, 488, "x / D", 15, 0, GREY, "rm")
    return im


a, b = fields("a"), fields("b")
both = Image.new("RGB", (W, 1017), RULE)
both.paste(plate(a[-1], 20), (0, 0))
both.paste(plate(b[-1], 100), (0, 509))
both.save(DEST / "compare.png")

t, v = read(ROOT / "b.csv")
_, cross, f, _ = measure(t, v)
t0, t1 = cross[-2:]
assert 132.125 <= t0 < t1 <= 144


def frame(phase):
    time = t0 + phase * (t1 - t0)
    index = (time - 132.125) * 8
    j = int(index)
    field = b[j] * (1 - index + j) + b[j + 1] * (index - j)
    im = Image.new("RGB", (W, 616), INK)
    im.paste(plate(field, 100, True))
    d = ImageDraw.Draw(im)
    label(d, 34, 546, "PROBE   /   x = 4D", 15, 0, "#bbd3ce")
    label(d, 34, 578, "v/U  %+.3f" % np.interp(time, t, v), 20, 0, PAPER)
    label(d, 985, 546, "STROUHAL", 15, 0, "#bbd3ce", "rm")
    label(d, 985, 578, f"{f:.4f}", 25, 0, PAPER, "rm")
    wave = Image.new("RGB", (620 * 3, 100 * 3), INK)
    wd = ImageDraw.Draw(wave)
    u = np.linspace(t0, t1, 1801)
    y = 150 - np.interp(u, t, v) * 159
    wd.line((30, 150, 1830, 150), "#47616c", 3)
    wd.line([(30 + i, float(z)) for i, z in enumerate(y)], "#85bfc1", 8)
    k = int(phase * 1800)
    if k > 0:
        wd.line([(30 + i, float(z)) for i, z in enumerate(y[: k + 1])], PAPER, 8)
    x = 30 + k
    wd.ellipse(
        (x - 21, y[k] - 21, x + 21, y[k] + 21), "#ff7546", outline=PAPER, width=5
    )
    im.paste(wave.resize((620, 100), Image.Resampling.LANCZOS), (230, 512))
    return im


im = frame(0.38)
im.save(DEST / "preview.png")
if "--preview" not in sys.argv:
    pal = im.quantize(248, method=Image.Quantize.MEDIANCUT)
    pal.putpalette(
        pal.getpalette()[:744]
        + [255, 117, 70, 246, 243, 233, 20, 46, 58] * 2
        + [133, 191, 193, 73, 102, 105]
    )
    frames = [
        frame(i / 42)
        .resize((896, 539), Image.Resampling.LANCZOS)
        .quantize(palette=pal, dither=Image.Dither.NONE)
        for i in range(42)
    ]
    frames[0].save(
        DEST / "wake.gif",
        save_all=True,
        append_images=frames[1:],
        duration=80,
        loop=0,
        disposal=1,
        optimize=False,
    )

# Same axes for both signals. Show the spin-up as well as the sampling window.
chart = Image.new("RGB", (W, 460), PAPER)
d = ImageDraw.Draw(chart)
label(d, 32, 40, "Probe history", 36, 1)
label(d, 984, 43, "x = 4D     /     y = 0", 16, 0, GREY, "rm")
for j, (file, re) in enumerate([("a", 20), ("b", 100)]):
    times, speed = read(ROOT / (file + ".csv"))
    y = 158 + 164 * j
    d.rectangle((555, y - 79, 987, y + 79), "#e5e9e0")
    label(d, 25, y - 47, "Re " + str(re), 17, 2)
    label(d, 25, y, "v/U", 16, 0, GREY)
    for h in [-0.6, 0, 0.6]:
        d.line((123, y - h * 100, 987, y - h * 100), RULE)
        label(d, 114, y - h * 100, f"{h:g}", 12, 0, GREY, "rm")
    d.line(
        [(123 + 6 * x, y - 100 * z) for x, z in zip(times, speed)],
        INK if j == 0 else RED,
        2,
    )
for q in range(0, 145, 24):
    label(d, 123 + q * 6, 420, str(q), 14, 0, GREY, "mm")
label(d, 25, 420, "tU/D", 15, 0, GREY)
label(d, 573, 113, "FREQUENCY WINDOW", 14, 0, GREY)
chart.save(DEST / "history.png")

# Self-contained, quantized field viewer. Zero vorticity maps to 127.
import base64
import gzip


def encode(raw):
    return base64.b64encode(raw).decode("ascii")


template = Path(__file__).with_name("viewer.html").read_text(encoding="utf8")
# 1017 levels in [-3, 3]. Row-wise first differences improve compression.
quantized = np.rint(np.clip(np.concatenate([a, b]), -3, 3) * (508 / 3) + 508).astype(
    "int16"
)
q = np.diff(quantized, axis=-1, prepend=np.zeros_like(quantized[:, :, :1])).astype(
    "<i2"
)
ramp = lut[np.rint(np.linspace(0, 6000, 255)).astype(int)]
(DEST / "wake.html").write_text(
    template.replace("COLOR_BYTES", encode(ramp.tobytes())).replace(
        "FIELD_BYTES", encode(gzip.compress(q.tobytes(), compresslevel=6, mtime=0))
    ),
    encoding="utf8",
)
