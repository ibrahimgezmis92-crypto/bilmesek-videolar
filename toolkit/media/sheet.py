"""cand/ klasöründeki jpg'lerden etiketli temas sayfası: python sheet.py CANDDIR OUT.jpg"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(os.path.join(d, "c*.jpg")))
W, H, C = 300, 220, 6
R = (len(fs) + C - 1) // C
sh = Image.new("RGB", (W * C, H * R), "black")
font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 28)
for i, f in enumerate(fs):
    try:
        im = Image.open(f).convert("RGB")
    except Exception:
        continue
    im.thumbnail((W - 4, H - 4))
    x, y = (i % C) * W, (i // C) * H
    sh.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
    ImageDraw.Draw(sh).text((x + 6, y + 4), os.path.basename(f)[:-4], fill="yellow", font=font, stroke_width=3, stroke_fill="black")
sh.save(out, quality=85)
print(len(fs))
