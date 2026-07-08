#!/usr/bin/env python3
"""
annotate_photo.py — put numbered, color-coded pins on a host photo for SOP reference.

Use to label makeup zones or outfit layers on a real host crop. Tune pin positions
per photo (3/4-turned faces shift features) by viewing the output and adjusting.

    from annotate_photo import annotate
    annotate("crop.jpg",
             pins=[(1,0.50,0.15,"#0E9A8C"),(2,0.58,0.21,"#8B5A2B"),(6,0.51,0.40,"#C0392B")],
             out="annot.jpg")

pins: list of (number, frac_x, frac_y, hex_color). Coordinates are fractions of the
image width/height (0..1). The function upscales x2 for crisp markers.

Reusable color codes:
  Makeup: 1 base #0E9A8C · 2 alis #8B5A2B · 3 mata #7B4FB5 · 4 pipi #E85D9B · 5 hidung #E8893B · 6 bibir #C0392B
  Outfit: 1 outer #16607A · 2 vest #E8622A · 3 inner #475569 · 4 bawahan #8B5A2B · 5 aksesoris #7B4FB5
"""
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def annotate(img_path, pins, out, upscale=2, r_frac=0.05):
    im = Image.open(img_path).convert("RGB")
    if upscale != 1:
        im = im.resize((im.width*upscale, im.height*upscale), Image.LANCZOS)
    W, H = im.size
    d = ImageDraw.Draw(im, "RGBA")
    r = int(W * r_frac)
    f = ImageFont.truetype(FONT, int(r*1.1))
    for (num, fx, fy, color) in pins:
        cx, cy = int(W*fx), int(H*fy)
        d.ellipse([cx-r-3, cy-r-3, cx+r+3, cy+r+3], fill=(255,255,255,235))  # white halo
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)
        t = str(num)
        bb = d.textbbox((0,0), t, font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]
        d.text((cx-tw/2-bb[0], cy-th/2-bb[1]), t, fill="white", font=f)
    im.save(out, quality=88)
    print("saved", out, im.size)
    return out

if __name__ == "__main__":
    # demo (edit paths/pins to your image)
    annotate("crop.jpg",
             pins=[(1,0.50,0.15,"#0E9A8C"),(2,0.58,0.21,"#8B5A2B"),(3,0.60,0.25,"#7B4FB5"),
                   (4,0.39,0.31,"#E85D9B"),(5,0.51,0.28,"#E8893B"),(6,0.51,0.40,"#C0392B")],
             out="annot.jpg")
