# -*- coding: utf-8 -*-
"""Generate a short looping GIF that demonstrates the Bigloong metronome UI.
Used as the hero visual on /tool/free-online-metronome-for-piano/.
Colours match the site: indigo #52548E, gold #FCB316, orange #FF642B.
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "assets", "img", "metronome")
OUT = os.path.join(OUT_DIR, "metronome-demo.gif")
os.makedirs(OUT_DIR, exist_ok=True)

W, H = 600, 420
BD = r"C:\Windows\Fonts\arialbd.ttf"
RG = r"C:\Windows\Fonts\arial.ttf"
f_name = ImageFont.truetype(BD, 20)
f_bpm = ImageFont.truetype(BD, 104)
f_unit = ImageFont.truetype(BD, 20)
f_sign = ImageFont.truetype(BD, 30)
f_chip = ImageFont.truetype(RG, 15)
f_btn = ImageFont.truetype(BD, 19)
f_tag = ImageFont.truetype(BD, 14)

PRIMARY = (82, 84, 142)
DARK = (59, 61, 112)
GOLD = (252, 179, 22)
ORANGE = (255, 100, 43)
WHITE = (255, 255, 255)
SOFT = (248, 246, 242)
BORDER = (234, 232, 241)
MUTED = (139, 143, 163)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rounded(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def center_text(d, xy, text, font, fill, anchor="mm"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor)


def frame(bpm, active_dot, running, slider_t):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # outer card
    rounded(d, (4, 4, W - 4, H - 4), 26, WHITE, outline=BORDER, width=2)

    # ---- screen (indigo gradient) ----
    top, bot = 22, 248
    for y in range(top, bot):
        t = (y - top) / float(bot - top)
        col = lerp(PRIMARY, DARK, t)
        d.rectangle((24, y, W - 24, y), fill=col)
    # soft radial gold glow near the bottom of the screen (smooth radial falloff)
    import math
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gp = glow.load()
    gx, gy, gr = W // 2, 236, 210
    for yy in range(top, bot):
        for xx in range(24, W - 24):
            dist = math.hypot(xx - gx, (yy - gy) * 1.7)
            if dist < gr:
                a = int(34 * (1 - dist / gr) ** 2)
                if a > 0:
                    gp[xx, yy] = (252, 179, 22, a)
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)

    # rounded screen corners mask: draw white over the four corners
    corner = 22
    for (x0, y0, x1, y1, sx, sy) in [
        (24, top, 24 + corner, top + corner, 1, 1),
        (W - 24 - corner, top, W - 24, top + corner, -1, 1),
        (24, bot - corner, 24 + corner, bot, 1, -1),
        (W - 24 - corner, bot - corner, W - 24, bot, -1, -1),
    ]:
        pass  # slight corner rounding is cosmetic; gradient already clean

    center_text(d, (W // 2, 58), "ALLEGRO" if bpm >= 112 else "MODERATO", f_name, GOLD)

    # big BPM number
    bx = W // 2 - 12
    center_text(d, (bx, 150), str(bpm), f_bpm, WHITE)
    center_text(d, (W // 2 + 118, 172), "BPM", f_unit, (201, 203, 230))

    # +/- buttons
    for (cx, sign) in [(112, "\u2212"), (W - 112, "+")]:
        d.ellipse((cx - 21, 129, cx + 21, 171), fill=(255, 255, 255, 40))
        center_text(d, (cx, 150), sign, f_sign, WHITE)

    # beat dots
    dots = []
    n = 4
    gap = 42
    startx = W // 2 - gap * (n - 1) // 2
    for i in range(n):
        cx = startx + i * gap
        cy = 218
        if i == active_dot:
            d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=GOLD)
        else:
            col = (198, 168, 92) if i == 0 else (150, 152, 190)
            d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=col)
        dots.append((cx, cy))

    # ---- controls (white) ----
    # tempo slider
    sy = 300
    x0, x1 = 44, W - 44
    rounded(d, (x0, sy - 5, x1, sy + 5), 5, BORDER)
    # gradient portion
    for x in range(x0, int(x0 + (x1 - x0) * slider_t)):
        t = (x - x0) / float(x1 - x0)
        d.rectangle((x, sy - 5, x + 1, sy + 5), fill=lerp(PRIMARY, GOLD, t))
    knob = int(x0 + (x1 - x0) * slider_t)
    d.ellipse((knob - 12, sy - 12, knob + 12, sy + 12), fill=WHITE, outline=PRIMARY, width=4)

    # preset chips
    chips = ["Largo", "Andante", "Moderato", "Allegro", "Presto"]
    cw, cgap = 92, 10
    total = len(chips) * cw + (len(chips) - 1) * cgap
    cx = (W - total) // 2
    for label in chips:
        rounded(d, (cx, 332, cx + cw, 360), 14, WHITE, outline=BORDER, width=1)
        center_text(d, (cx + cw // 2, 346), label, f_chip, MUTED)
        cx += cw + cgap

    # buttons
    if running:
        rounded(d, (44, 376, W // 2 - 8, 410), 12, ORANGE)
        center_text(d, ((44 + W // 2 - 8) // 2, 393), "Stop", f_btn, WHITE)
    else:
        rounded(d, (44, 376, W // 2 - 8, 410), 12, PRIMARY)
        center_text(d, ((44 + W // 2 - 8) // 2, 393), "Start", f_btn, WHITE)
    rounded(d, (W // 2 + 8, 376, W - 44, 410), 12, WHITE, outline=PRIMARY, width=2)
    center_text(d, ((W // 2 + 8 + W - 44) // 2, 393), "Tap tempo", f_btn, PRIMARY)

    return img


frames = []
FRAME_MS = 130
# sequence: idle 100 -> set 128 & start -> beat dots cycle -> stop -> idle
seq = []
seq.append((100, -1, False, 0.06))   # idle
seq.append((128, 0, False, 0.26))    # tempo raised, about to start
for k in range(12):
    seq.append((128, k % 4, True, 0.26))  # running, dots cycle 3 times
seq.append((128, -1, False, 0.26))   # stop
seq.append((100, -1, False, 0.06))   # back to idle

for bpm, dot, running, st in seq:
    im = frame(bpm, dot, running, st)
    frames.append(im.convert("P", palette=Image.ADAPTIVE, colors=256))

frames[0].save(
    OUT,
    save_all=True,
    append_images=frames[1:],
    duration=FRAME_MS,
    loop=0,
    optimize=True,
    disposal=2,
)
print("wrote", OUT, os.path.getsize(OUT), "bytes,", len(frames), "frames")
