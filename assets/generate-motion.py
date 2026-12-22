#!/usr/bin/env python3
"""Render a one-pass editorial banner from generated optical still life artwork."""
from math import cos, pi
from pathlib import Path
import argparse
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--display-font", required=True, type=Path)
parser.add_argument("--body-font", required=True, type=Path)
args = parser.parse_args()
W, H = 900, 300
SOURCE = Image.open(ROOT / "cover-art.webp").convert("RGB")
INK = "#111B42"
BLUE = "#2948B8"
title = ImageFont.truetype(str(args.display_font), 65)
role = ImageFont.truetype(str(args.body_font), 28)

# Text stays fixed, visible from frame 1. Only the photograph drifts gently.
def frame(progress):
    zoom = 1 + 0.035 * (1 - cos(2 * pi * progress)) / 2
    width, height = SOURCE.width / zoom, SOURCE.height / zoom
    left = (SOURCE.width - width) * 0.3
    top = (SOURCE.height - height) / 2
    canvas = SOURCE.crop((round(left), round(top), round(left + width), round(top + height))).resize(
        (W, H), Image.Resampling.LANCZOS
    )
    canvas.info.clear()
    draw = ImageDraw.Draw(canvas)
    draw.text((42, 56), "Bobby Fajar", font=title, fill=INK, anchor="lt")
    draw.text((42, 125), "Christian", font=title, fill=BLUE, anchor="lt")
    draw.text((45, 216), "Frontend · UI/UX", font=role, fill=INK, anchor="lt")
    return canvas

# One global palette eliminates flicker; the still is also the resting frame.
still = frame(0)
still.save(ROOT / "profile-cover.webp", quality=93, method=6)
palette_source = Image.new("RGB", (W, H * 3))
for i, progress in enumerate((0, 0.25, 0.5)):
    palette_source.paste(frame(progress), (0, H * i))
palette = palette_source.quantize(colors=192, dither=Image.Dither.NONE)
frames = [frame(i / 14).quantize(palette=palette, dither=Image.Dither.NONE) for i in range(15)]
for image in frames:
    image.info.clear()
frames[0].save(
    ROOT / "profile-cover.gif", save_all=True, append_images=frames[1:],
    duration=[500] + [150] * 13 + [700], optimize=True, disposal=1,
    # Omit loop for a single pass, keeping the final still visible.
)
