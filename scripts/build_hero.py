#!/usr/bin/env python3
"""
build_hero.py - deterministic email hero builder.

Stamps a logo + title + optional subtitle onto a background image,
output at a fixed email width. Same inputs -> same output, every time.

Usage:
  python3 build_hero.py \
      --bg path/to/background.jpg \
      --logo path/to/logo.png \
      --title "AUCKLAND" \
      --subtitle "PRESALE WED 3 JUNE" \
      --out hero.png

Layout (locked):
  - 600x750 canvas (4:5 portrait, email-body friendly; change with --height)
  - background scaled to cover, centred
  - bottom scrim gradient so text stays legible over busy images
  - logo centred, top third
  - title lower third, bold, white
  - subtitle under title, smaller, muted white
"""

import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import os

# ---- locked layout constants ----
WIDTH = 600
HEIGHT = 750
MARGIN = 40
LOGO_W = 150        # logo target width in px (centred, top third)
SCRIM_HEIGHT = 360    # height of bottom dark gradient
SCRIM_MAX_ALPHA = 200 # 0-255, darkness at very bottom
TITLE_SIZE = 64
SUB_SIZE = 22
TITLE_COLOR = (255, 255, 255, 255)
SUB_COLOR = (220, 220, 220, 255)


def load_font(size, bold=True):
    # Try common system fonts; fall back to PIL default.
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def cover(img, w, h):
    """Scale image to cover w x h, centre-crop."""
    src_ratio = img.width / img.height
    dst_ratio = w / h
    if src_ratio > dst_ratio:
        new_h = h
        new_w = int(h * src_ratio)
    else:
        new_w = w
        new_h = int(w / src_ratio)
    img = img.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - w) // 2
    top = (new_h - h) // 2
    return img.crop((left, top, left + w, top + h))


def key_black_to_alpha(logo, threshold=40):
    """Turn a white-on-black logo into white-on-transparent.
    Alpha = luminance, so white stays opaque, black becomes clear,
    anti-aliased edges stay smooth."""
    rgb = np.array(logo.convert("RGB")).astype(np.float32)
    lum = rgb.mean(axis=2)
    alpha = np.clip((lum - threshold) / (255 - threshold) * 255, 0, 255).astype(np.uint8)
    out = np.dstack([
        np.full_like(lum, 255),
        np.full_like(lum, 255),
        np.full_like(lum, 255),
        alpha,
    ]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def bottom_scrim(w, h, scrim_h, max_alpha):
    """Transparent at top, dark at bottom - a vertical gradient band."""
    grad = Image.new("L", (1, scrim_h), 0)
    for y in range(scrim_h):
        grad.putpixel((0, y), int(max_alpha * (y / scrim_h) ** 1.4))
    grad = grad.resize((w, scrim_h))
    scrim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    black = Image.new("RGBA", (w, scrim_h), (0, 0, 0, 255))
    black.putalpha(grad)
    scrim.paste(black, (0, h - scrim_h), black)
    return scrim


def build(bg_path, logo_path, title, subtitle, out_path,
          width=WIDTH, height=HEIGHT):
    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 255))

    # background, cover-fit
    bg = Image.open(bg_path).convert("RGB")
    bg = cover(bg, width, height)
    canvas.paste(bg, (0, 0))

    # scrim for legibility
    canvas = Image.alpha_composite(canvas, bottom_scrim(width, height, SCRIM_HEIGHT, SCRIM_MAX_ALPHA))

    draw = ImageDraw.Draw(canvas)

    # logo centred horizontally, top third vertically, keyed to transparent
    logo = key_black_to_alpha(Image.open(logo_path))
    ratio = LOGO_W / logo.width
    logo = logo.resize((LOGO_W, int(logo.height * ratio)), Image.LANCZOS)
    lx = (width - LOGO_W) // 2
    ly = (height // 3) - (logo.height // 2)
    canvas.alpha_composite(logo, (lx, ly))

    # title lower third
    title_font = load_font(TITLE_SIZE, bold=True)
    sub_font = load_font(SUB_SIZE, bold=False)

    sub_h = SUB_SIZE + 8 if subtitle else 0
    # title baseline
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_h = title_bbox[3] - title_bbox[1]
    title_y = height - MARGIN - title_h - sub_h - 12

    draw.text((MARGIN, title_y), title, font=title_font, fill=TITLE_COLOR)

    if subtitle:
        draw.text((MARGIN, height - MARGIN - SUB_SIZE - 4), subtitle,
                  font=sub_font, fill=SUB_COLOR)

    canvas.convert("RGB").save(out_path, "JPEG", quality=88, optimize=True)
    size_kb = os.path.getsize(out_path) / 1024
    print(f"Wrote {out_path} ({width}x{height}, {size_kb:.0f}KB)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--bg", required=True)
    p.add_argument("--logo", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--subtitle", default="")
    p.add_argument("--out", required=True)
    p.add_argument("--width", type=int, default=WIDTH)
    p.add_argument("--height", type=int, default=HEIGHT)
    a = p.parse_args()
    build(a.bg, a.logo, a.title, a.subtitle, a.out, a.width, a.height)
