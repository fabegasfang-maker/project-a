#!/usr/bin/env python3
"""Generate PWA icons: dark gray background + white baht logo."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BG = (31, 41, 55)  # #1f2937
WHITE = (255, 255, 255)
OUT = Path("docs")

def make_icon(size: int) -> Image.Image:
    im = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(im)
    cx = cy = size / 2
    s = size / 512.0
    r_out = 165 * s
    stroke = max(2, int(14 * s))
    d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=WHITE, width=stroke)
    r_in = 148 * s
    d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], outline=WHITE, width=max(1, int(3 * s)))
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(200 * s)
    )
    text = "฿"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = cx - tw / 2 - bbox[0]
    y = cy - th / 2 - bbox[1] - int(6 * s)
    d.text((x, y), text, fill=WHITE, font=font)
    return im

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for size, name in [(512, "icon-512.png"), (192, "icon-192.png"), (180, "icon-180.png")]:
        path = OUT / name
        make_icon(size).save(path, optimize=True)
        print(f"wrote {path} ({path.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
