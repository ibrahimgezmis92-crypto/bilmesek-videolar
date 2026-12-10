"""Bilmesen De Olur — logo generator. Renders the mark in 3 palettes + profile picture + video watermarks."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
OUT = os.path.dirname(os.path.abspath(__file__)) + "/out"
os.makedirs(OUT, exist_ok=True)

PALETTES = {
    # bubble, text, outline, shadow, face, face_ink
    "genz":    dict(bubble=(198, 255, 61), text=(20, 16, 32), line=(20, 16, 32), shadow=(255, 61, 139), face=(255, 61, 139), fink=(20, 16, 32)),
    "vintage": dict(bubble=(236, 220, 186), text=(44, 30, 20), line=(44, 30, 20), shadow=(160, 32, 26), face=(160, 32, 26), fink=(236, 220, 186)),
    "navy":    dict(bubble=(255, 255, 255), text=(12, 20, 36), line=(12, 20, 36), shadow=(255, 201, 51), face=(255, 201, 51), fink=(12, 20, 36)),
}

WHITE = (255, 255, 255)

def mascot(d, cx, cy, r, p, style, lw):
    """Lively mascot. style: 'dil' (wink + tongue), 'sirit' (side-eye smirk), 'cool' (shades + grin)."""
    k = r / 190; ink = p["line"]; ew = max(3, int(20 * k))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=p["face"], outline=ink, width=lw)
    # blush
    for bx in (-1, 1):
        d.ellipse([cx + bx * 118 * k - 34 * k, cy + 30 * k - 18 * k, cx + bx * 118 * k + 34 * k, cy + 30 * k + 18 * k], fill=(255, 150, 175) if p["face"] != (255, 150, 175) else (255, 110, 150))
    def big_eye(ex, ey, er, look=(0.3, -0.2)):
        d.ellipse([ex - er, ey - er * 1.12, ex + er, ey + er * 1.12], fill=WHITE, outline=ink, width=ew)
        pr = er * 0.55; px, py = ex + look[0] * er * 0.45, ey + look[1] * er * 0.45
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=ink)
        d.ellipse([px + pr * 0.15, py - pr * 0.65, px + pr * 0.6, py - pr * 0.2], fill=WHITE)
    if style == "dil":
        big_eye(cx - 66 * k, cy - 50 * k, 46 * k, (0.6, -0.1))
        d.arc([cx + 26 * k, cy - 92 * k, cx + 116 * k, cy - 22 * k], 200, 340, fill=ink, width=ew)      # wink ^
        d.line([cx - 112 * k, cy - 112 * k, cx - 30 * k, cy - 132 * k], fill=ink, width=ew)              # raised brow
        mouth = [cx - 92 * k, cy - 20 * k, cx + 92 * k, cy + 120 * k]
        d.chord(mouth, 0, 180, fill=ink)
        # tongue hanging out, drawn on top
        d.rounded_rectangle([cx - 5 * k, cy + 60 * k, cx + 75 * k, cy + 160 * k], 40 * k, fill=(255, 92, 120), outline=ink, width=ew)
        d.line([cx + 35 * k, cy + 80 * k, cx + 35 * k, cy + 130 * k], fill=(200, 40, 80), width=max(2, ew // 2))
        d.line([mouth[0] + 10 * k, cy + 50 * k, mouth[2] - 10 * k, cy + 50 * k], fill=ink, width=ew)
    elif style == "sirit":
        big_eye(cx - 62 * k, cy - 40 * k, 44 * k, (0.8, -0.3)); big_eye(cx + 62 * k, cy - 40 * k, 44 * k, (0.8, -0.3))
        d.line([cx - 110 * k, cy - 120 * k, cx - 30 * k, cy - 140 * k], fill=ink, width=ew)               # raised brow
        d.line([cx + 25 * k, cy - 105 * k, cx + 105 * k, cy - 100 * k], fill=ink, width=ew)               # flat brow
        # smirk with teeth
        d.pieslice([cx - 80 * k, cy + 10 * k, cx + 110 * k, cy + 120 * k], 0, 180, fill=WHITE, outline=ink, width=ew)
        d.line([cx - 75 * k, cy + 65 * k, cx + 105 * k, cy + 65 * k], fill=ink, width=ew)
        for tx in (-30, 15, 60): d.line([cx + tx * k, cy + 65 * k, cx + tx * k, cy + 115 * k], fill=ink, width=max(2, ew // 2))
    else:  # cool
        d.rounded_rectangle([cx - 140 * k, cy - 85 * k, cx - 12 * k, cy - 5 * k], 30 * k, fill=ink)
        d.rounded_rectangle([cx + 12 * k, cy - 85 * k, cx + 140 * k, cy - 5 * k], 30 * k, fill=ink)
        d.line([cx - 20 * k, cy - 65 * k, cx + 20 * k, cy - 65 * k], fill=ink, width=ew)
        for gx in (-110, 42): d.line([cx + gx * k, cy - 70 * k, cx + (gx + 40) * k, cy - 70 * k], fill=WHITE, width=max(2, ew // 2))
        d.chord([cx - 85 * k, cy + 10 * k, cx + 85 * k, cy + 125 * k], 0, 180, fill=ink)
        d.rounded_rectangle([cx - 72 * k, cy + 70 * k, cx + 72 * k, cy + 88 * k], 6 * k, fill=WHITE)
        # sparkle
        sx, sy, ss = cx + 175 * k, cy - 150 * k, 45 * k
        d.polygon([(sx, sy - ss), (sx + ss * 0.25, sy - ss * 0.25), (sx + ss, sy), (sx + ss * 0.25, sy + ss * 0.25), (sx, sy + ss), (sx - ss * 0.25, sy + ss * 0.25), (sx - ss, sy), (sx - ss * 0.25, sy - ss * 0.25)], fill=WHITE, outline=ink)

def mark(p, S=1600, angle=-5, l1="bilmesek", l2="de olur", style="dil"):
    S0 = S; S = int(S * 1.35)
    """Speech-bubble sticker with 'bilmesen / de olur' + a 'meh' wink face. Returns RGBA at S x S (transparent)."""
    k = S0 / 1600
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    f = ImageFont.truetype(FONT, int(250 * k))
    w1, w2 = d.textlength(l1, font=f), d.textlength(l2, font=f)
    tw = max(w1, w2); pad_x, pad_y = 120 * k, 95 * k; lh = 285 * k
    bw, bh = tw + 2 * pad_x, 2 * lh + 2 * pad_y - 40 * k
    x0, y0 = (S - bw) / 2, (S - bh) / 2 - 60 * k
    x1, y1 = x0 + bw, y0 + bh
    r = 150 * k; lw = int(30 * k); sh = 42 * k
    tail = [(x0 + 200 * k, y1 - 60 * k), (x0 + 110 * k, y1 + 190 * k), (x0 + 440 * k, y1 - 60 * k)]
    # build the bubble+tail silhouette as a mask, then dilate it for a clean outline and offset shadow
    M = Image.new("L", (S, S), 0); md = ImageDraw.Draw(M)
    md.rounded_rectangle([x0, y0, x1, y1], r, fill=255); md.polygon(tail, fill=255)
    def dilate(m, px):
        return m.filter(ImageFilter.GaussianBlur(px / 2)).point(lambda v: 255 if v > 8 else 0)
    O = dilate(M, lw)
    shadow = Image.new("RGBA", (S, S), p["line"] + (255,)); L.paste(shadow, (int(sh), int(sh)), O)
    inner = dilate(M, lw * 0.15); L.paste(Image.new("RGBA", (S, S), p["shadow"] + (255,)), (int(sh), int(sh)), inner)
    L.paste(Image.new("RGBA", (S, S), p["line"] + (255,)), (0, 0), O)
    L.paste(Image.new("RGBA", (S, S), p["bubble"] + (255,)), (0, 0), M)
    d = ImageDraw.Draw(L)
    # text (left aligned, second line nudged right for rhythm)
    tx = x0 + pad_x
    d.text((tx, y0 + pad_y - 30 * k), l1, font=f, fill=p["text"])
    d.text((tx + (tw - w2), y0 + pad_y - 30 * k + lh), l2, font=f, fill=p["text"])
    fc = (x1 + 55 * k, y0 - 75 * k); fr = 230 * k
    d.ellipse([fc[0] - fr + sh * 0.7, fc[1] - fr + sh * 0.7, fc[0] + fr + sh * 0.7, fc[1] + fr + sh * 0.7], fill=p["line"])
    mascot(d, fc[0], fc[1], fr, p, style, lw)
    L = L.rotate(angle, resample=Image.BICUBIC, center=(S / 2, S / 2))
    im.alpha_composite(L)
    bb = im.getbbox()
    return im.crop(bb)

def fit(img, w):
    return img.resize((w, int(img.height * w / img.width)), Image.LANCZOS)

def profile(p_name, bg_top, bg_bot):
    S = 1080
    g = Image.new("RGB", (S, S))
    for y in range(S):
        t = y / S; g.paste(tuple(int(a * (1 - t) + b * t) for a, b in zip(bg_top, bg_bot)), (0, y, S, y + 1))
    g = g.convert("RGBA")
    m = fit(mark(PALETTES[p_name], 2400), 880)   # circle-safe: keep inside ~80% diameter
    g.alpha_composite(m, ((S - m.width) // 2, (S - m.height) // 2 + 10))
    return g.convert("RGB")

if __name__ == "__main__":
    for n, p in PALETTES.items():
        m = mark(p, 2400)
        fit(m, 1600).save(f"{OUT}/logo-{n}.png", optimize=True)
        fit(m, 300).save(f"{OUT}/watermark-{n}.png", optimize=True)
    profile("genz", (40, 16, 82), (98, 38, 200)).save(f"{OUT}/profil-fotografi.png", optimize=True)
    print("ok")
