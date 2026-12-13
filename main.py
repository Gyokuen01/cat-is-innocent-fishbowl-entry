#!/usr/bin/env python3
"""The Cat Is Innocent: a serene, haloed cat whose head is still
inside the goldfish bowl, goldfish included. One clue, no caption.

Drawn procedurally with Pillow at 4x and downscaled for smooth edges.
Deterministic: no randomness, no network, no external assets.
Writes /output/entry.png (1024x1024).
"""

import math
import os

from PIL import Image, ImageDraw

S = 4  # supersampling factor
W = 1024

INK = (38, 50, 56)
CREAM = (255, 243, 220)
FLOOR = (244, 201, 148)
RUG = (46, 160, 155)
RUG_DARK = (35, 128, 124)
WHITE = (255, 255, 255)
GREY = (176, 190, 197)
PINK = (244, 143, 177)
BLUSH = (248, 187, 208)
GOLD = (255, 193, 7)
GLASS = (127, 200, 216)
WATER = (79, 172, 214, 105)
FISH = (255, 127, 39)
FISH_DARK = (230, 96, 20)


def sc(v):
    return int(round(v * S))


def box(cx, cy, rx, ry):
    return [sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)]


def ellipse(d, cx, cy, rx, ry, **kw):
    if "width" in kw:
        kw["width"] = sc(kw["width"])
    d.ellipse(box(cx, cy, rx, ry), **kw)


def line(d, pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")


def poly(d, pts, **kw):
    if "width" in kw:
        kw["width"] = sc(kw["width"])
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def arc(d, cx, cy, rx, ry, start, end, fill, width):
    d.arc(box(cx, cy, rx, ry), start, end, fill=fill, width=sc(width))


def draw_room(d):
    d.rectangle([0, 0, sc(W), sc(W)], fill=CREAM)
    d.rectangle([0, sc(748), sc(W), sc(W)], fill=FLOOR)
    line(d, [(0, 748), (W, 748)], (222, 172, 116), 6)
    # Round rug the saint sits on.
    ellipse(d, 512, 892, 428, 104, fill=RUG)
    ellipse(d, 512, 892, 352, 78, outline=RUG_DARK, width=7)
    # Puddle that escaped the bowl.
    ellipse(d, 512, 946, 238, 34, fill=(168, 216, 234))
    ellipse(d, 330, 928, 52, 13, fill=(168, 216, 234))
    ellipse(d, 706, 924, 64, 15, fill=(168, 216, 234))


def draw_halo(img):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ellipse(d, 512, 84, 158, 36, outline=GOLD + (255,), width=19)
    ellipse(d, 512, 84, 158, 36, outline=(255, 224, 130, 255), width=6)
    layer = layer.rotate(5, resample=Image.BICUBIC,
                         center=(sc(512), sc(84)))
    img.alpha_composite(layer)


def draw_cat(d):
    # Tail curled neatly around the base, tip resting in front.
    arc(d, 512, 812, 292, 138, 8, 172, GREY, 52)
    arc(d, 512, 812, 292, 138, 8, 172, INK, 4)
    for ang in (28, 52, 76, 100, 124, 148):
        x = 512 + 292 * math.cos(math.radians(ang))
        y = 812 + 138 * math.sin(math.radians(ang))
        ellipse(d, x, y, 13, 24, fill=(120, 138, 148))
    ellipse(d, 792, 856, 46, 34, fill=GREY, outline=INK, width=7)

    # Sitting body: one calm pear.
    ellipse(d, 512, 742, 238, 238, fill=WHITE, outline=INK, width=10)
    # Haunches.
    ellipse(d, 322, 856, 104, 92, fill=WHITE, outline=INK, width=9)
    ellipse(d, 702, 856, 104, 92, fill=WHITE, outline=INK, width=9)
    # Belly patch.
    ellipse(d, 512, 796, 128, 150, fill=(255, 248, 238))
    # Front legs pressed together, paws side by side like a statue.
    for cx in (466, 558):
        d.rounded_rectangle(
            [sc(cx - 42), sc(742), sc(cx + 42), sc(946)],
            radius=sc(40), fill=WHITE, outline=INK, width=sc(9))
        line(d, [(cx - 15, 922), (cx - 15, 942)], INK, 6)
        line(d, [(cx + 15, 922), (cx + 15, 942)], INK, 6)


def draw_head(d):
    # Ears, folded politely inside the bowl.
    poly(d, [(372, 330), (392, 196), (486, 272)],
         fill=WHITE, outline=INK, width=10)
    poly(d, [(652, 330), (632, 196), (538, 272)],
         fill=GREY, outline=INK, width=10)
    poly(d, [(400, 302), (410, 238), (456, 278)], fill=PINK)
    poly(d, [(624, 302), (614, 238), (568, 278)], fill=PINK)
    # Head.
    ellipse(d, 512, 408, 192, 178, fill=WHITE, outline=INK, width=10)
    arc(d, 512, 408, 192, 178, 0, 360, INK, 10)
    # Serene closed eyes: two downward arcs.
    arc(d, 438, 408, 42, 34, 18, 162, INK, 11)
    arc(d, 586, 408, 42, 34, 18, 162, INK, 11)
    # Tiny nose and a small, blameless smile.
    poly(d, [(494, 452), (530, 452), (512, 474)], fill=PINK,
         outline=INK, width=5)
    arc(d, 490, 462, 24, 20, 8, 150, INK, 7)
    arc(d, 534, 462, 24, 20, 30, 172, INK, 7)
    # Blush.
    ellipse(d, 392, 472, 34, 18, fill=BLUSH)
    ellipse(d, 632, 472, 34, 18, fill=BLUSH)
    # Whiskers, pressed flat against the glass.
    for dy, tilt in ((-16, -22), (6, 0), (28, 22)):
        line(d, [(398, 458 + dy), (292, 458 + dy + tilt)], INK, 6)
        line(d, [(626, 458 + dy), (732, 458 + dy + tilt)], INK, 6)


def draw_water_and_fish(img):
    # Water filling the lower half of the bowl, clipped to the glass.
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pts = []
    for x in range(240, 785, 8):
        y = 368 + 13 * math.sin((x - 240) / 62.0)
        pts.append((sc(x), sc(y)))
    pts += [(sc(784), sc(700)), (sc(240), sc(700))]
    d.polygon(pts, fill=WATER)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse(box(512, 408, 262, 262), fill=255)
    layer.putalpha(Image.composite(layer.getchannel("A"),
                                   Image.new("L", img.size, 0), mask))
    img.alpha_composite(layer)

    d = ImageDraw.Draw(img)
    # Bubbles rising past the innocent face.
    for cx, cy, r in ((330, 520, 15), (362, 462, 10), (316, 420, 8),
                      (700, 540, 12), (728, 486, 8)):
        ellipse(d, cx, cy, r, r, outline=(255, 255, 255), width=5)

    # The goldfish, still home, staring at its new roommate.
    fx, fy = 618, 338
    poly(d, [(fx + 54, fy), (fx + 108, fy - 46), (fx + 108, fy + 46)],
         fill=FISH_DARK, outline=INK, width=7)
    ellipse(d, fx, fy, 68, 46, fill=FISH, outline=INK, width=8)
    poly(d, [(fx - 6, fy - 44), (fx + 34, fy - 78), (fx + 44, fy - 34)],
         fill=FISH_DARK, outline=INK, width=6)
    arc(d, fx - 18, fy, 30, 44, 96, 264, FISH_DARK, 8)
    ellipse(d, fx - 44, fy - 12, 13, 13, fill=WHITE, outline=INK, width=5)
    ellipse(d, fx - 48, fy - 12, 6, 6, fill=INK)
    arc(d, fx - 66, fy + 16, 16, 13, 200, 330, INK, 6)


def draw_bowl(img):
    d = ImageDraw.Draw(img)
    # Glass sphere around the head.
    ellipse(d, 512, 408, 262, 262, outline=GLASS, width=15)
    ellipse(d, 512, 408, 262, 262, outline=(214, 242, 248), width=5)
    # Glass shine.
    arc(d, 512, 408, 224, 224, 128, 196, (255, 255, 255), 17)
    arc(d, 512, 408, 224, 224, 318, 344, (255, 255, 255), 12)
    # Drips escaping down the outside.
    for cx, cy in ((238, 560), (786, 596), (262, 680), (766, 712)):
        poly(d, [(cx, cy - 30), (cx - 15, cy + 12), (cx + 15, cy + 12)],
             fill=(127, 200, 216), outline=(79, 172, 214), width=4)
        ellipse(d, cx, cy + 12, 15, 14, fill=(127, 200, 216))


def main():
    img = Image.new("RGBA", (W * S, W * S), CREAM + (255,))
    d = ImageDraw.Draw(img)
    draw_room(d)
    draw_cat(d)
    draw_head(d)
    draw_water_and_fish(img)
    draw_bowl(img)
    draw_halo(img)
    img = img.convert("RGB").resize((W, W), Image.LANCZOS)

    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join("output", "entry.png")
        os.makedirs("output", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(out)


if __name__ == "__main__":
    main()
