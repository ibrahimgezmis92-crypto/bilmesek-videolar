"""Bilmesek De Olur — four logo concepts, each as transparent mark + circular profile picture + comparison sheet."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from logo import mark, PALETTES, fit, OUT

GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
ARCHIVO = GF + "archivoblack/ArchivoBlack-Regular.ttf"
ANTON = GF + "anton/Anton-Regular.ttf"
COMIC = GF + "comicrelief/ComicRelief-Bold.ttf"
INK = (20, 16, 32); LIME = (198, 255, 61); PINK = (255, 61, 139); RED = (160, 32, 26); PAPER = (236, 220, 186)
YEL = (255, 214, 64); NAVY = (12, 20, 36)

def meh_face(d, cx, cy, r, fill, ink, line, lw):
    """The shared mascot: dot eye + wink line + crooked mouth."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=line, width=lw)
    k = r / 165; ew = max(2, int(22 * k))
    d.ellipse([cx - 78 * k, cy - 52 * k, cx - 30 * k, cy - 4 * k], fill=ink)
    d.line([cx + 28 * k, cy - 26 * k, cx + 88 * k, cy - 38 * k], fill=ink, width=ew)
    d.line([cx - 62 * k, cy + 70 * k, cx + 70 * k, cy + 36 * k], fill=ink, width=ew)
    d.ellipse([cx - 72 * k, cy + 60 * k, cx - 52 * k, cy + 80 * k], fill=ink)
    d.ellipse([cx + 60 * k, cy + 26 * k, cx + 80 * k, cy + 46 * k], fill=ink)

# ---------- 2) Damga / mühür ----------
def stamp(S=2000, col=RED, bg=None):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2; R = S * 0.46
    for rr, w in [(R, int(S * 0.025)), (R * 0.70, int(S * 0.012))]:
        d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=col, width=w)
    # ring text
    f = ImageFont.truetype(ARCHIVO, int(S * 0.085)); txt = "BİLMESEK DE OLUR • BİLMESEK DE OLUR • "
    rt = R * 0.85; total = sum(d.textlength(ch, font=f) for ch in txt); ang = -math.pi / 2 - (math.pi * 2) * 0.0
    scale = (2 * math.pi * rt) / total
    a = -math.pi / 2
    for ch in txt:
        w = d.textlength(ch, font=f) * scale
        g = Image.new("RGBA", (int(S * 0.14), int(S * 0.14)), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((g.width / 2, g.height / 2), ch, font=f, fill=col, anchor="mm")
        th = a + (w / 2) / rt
        g = g.rotate(-math.degrees(th) - 90, resample=Image.BICUBIC)
        im.alpha_composite(g, (int(c + rt * math.cos(th) - g.width / 2), int(c + rt * math.sin(th) - g.height / 2)))
        a += w / rt
    meh_face(d, c, c, S * 0.24, col, PAPER, col, int(S * 0.012))
    # ink texture: knock out speckles
    import numpy as np
    arr = np.array(im); rng = np.random.default_rng(3)
    holes = rng.random(arr.shape[:2]) < 0.05; arr[holes, 3] = (arr[holes, 3] * 0.2).astype("uint8")
    im = Image.fromarray(arr).rotate(-8, resample=Image.BICUBIC)
    return im

# ---------- 3) Yapışkan not ----------
def sticky(S=2000):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    N = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(N)
    m = S * 0.14; x0, y0, x1, y1 = m, m, S - m, S - m
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([x0 + 30, y0 + 50, x1 + 30, y1 + 50], fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(40)))
    d.rectangle([x0, y0, x1, y1], fill=YEL)
    d.polygon([(x1 - S * 0.16, y1), (x1, y1 - S * 0.16), (x1, y1)], fill=(0, 0, 0, 0))
    d.polygon([(x1 - S * 0.16, y1), (x1, y1 - S * 0.16), (x1 - S * 0.14, y1 - S * 0.14)], fill=(225, 184, 40))
    f = ImageFont.truetype(COMIC, int(S * 0.135))
    for i, (t, dx) in enumerate([("bilmesek", 0), ("de olur", S * 0.10)]):
        d.text((x0 + S * 0.08 + dx, y0 + S * 0.10 + i * S * 0.17), t, font=f, fill=INK)
    # marker underline
    d.line([x0 + S * 0.16, y0 + S * 0.47, x1 - S * 0.16, y0 + S * 0.45], fill=PINK, width=int(S * 0.022))
    meh_face(d, x0 + S * 0.17, y1 - S * 0.15, S * 0.075, (255, 255, 255, 0), INK, INK, int(S * 0.012))
    im.alpha_composite(N.rotate(4, resample=Image.BICUBIC))
    # tape
    T = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(T).rectangle([S / 2 - S * 0.16, m - S * 0.05, S / 2 + S * 0.16, m + S * 0.05], fill=(255, 255, 255, 150))
    im.alpha_composite(T.rotate(-7, resample=Image.BICUBIC))
    return im

# ---------- 4) Monogram: b d (face) ----------
def monogram(S=2000, bg=LIME, fg=INK, face=PINK):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(ARCHIVO, int(S * 0.42))
    bw = d.textlength("bd", font=f); r = S * 0.14; gap = S * 0.03
    tot = bw + gap + 2 * r; x = (S - tot) / 2; base = S * 0.50
    d.text((x, base), "bd", font=f, fill=fg, anchor="ls")
    cx = x + bw + gap + r; cy = base - r * 1.0
    meh_face(d, cx, cy, r, face, fg, fg, int(S * 0.018))
    f2 = ImageFont.truetype(ARCHIVO, int(S * 0.083))
    d.text((S / 2, base + S * 0.17), "bilmesek de olur", font=f2, fill=fg, anchor="mm")
    return im.crop(im.getbbox())

def profile(mark_img, bg1, bg2, w=820, dy=0):
    S = 1080; g = Image.new("RGB", (S, S))
    for y in range(S):
        t = y / S; g.paste(tuple(int(a * (1 - t) + b * t) for a, b in zip(bg1, bg2)), (0, y, S, y + 1))
    g = g.convert("RGBA"); m = fit(mark_img, w)
    if m.height > w: m = m.resize((int(m.width * w / m.height), w), Image.LANCZOS)
    g.alpha_composite(m, ((S - m.width) // 2, (S - m.height) // 2 + dy))
    return g.convert("RGB")

if __name__ == "__main__":
    C = {}
    C["1-balon"] = (mark(PALETTES["genz"], 2400), profile(mark(PALETTES["genz"], 2400), (40, 16, 82), (98, 38, 200), 880))
    st = stamp(); C["2-damga"] = (st, profile(st, (240, 226, 194), (222, 202, 160), 900))
    sk = sticky(); C["3-yapiskan-not"] = (sk, profile(sk, (60, 24, 120), (98, 38, 200), 1000))
    mo = monogram(); C["4-monogram"] = (mo, profile(mo, (198, 255, 61), (170, 235, 40), 780, -10))
    for n, (m, p) in C.items():
        fit(m, 1600).save(f"{OUT}/bdo-logo-{n}.png", optimize=True)
        p.save(f"{OUT}/bdo-profil-{n}.png", optimize=True)
    for n in ("vintage", "navy"):
        fit(mark(PALETTES[n], 2400), 1600).save(f"{OUT}/bdo-logo-1-balon-{n}.png", optimize=True)
    # comparison sheet: big circle + phone-size circle + label
    sheet = Image.new("RGB", (2400, 900), (246, 246, 246)); sd = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(ARCHIVO, 44)
    for i, (n, (m, p)) in enumerate(C.items()):
        x = 40 + i * 590
        mask = Image.new("L", (520, 520), 0); ImageDraw.Draw(mask).ellipse([0, 0, 520, 520], fill=255)
        sheet.paste(p.resize((520, 520), Image.LANCZOS), (x, 40), mask)
        sm = Image.new("L", (110, 110), 0); ImageDraw.Draw(sm).ellipse([0, 0, 110, 110], fill=255)
        sheet.paste(p.resize((110, 110), Image.LANCZOS), (x + 205, 600), sm)
        sd.text((x + 260, 790), n.split("-", 1)[1].replace("-", " ").upper(), font=lf, fill=INK, anchor="mm")
    sheet.save(f"{OUT}/bdo-karsilastirma.png")
    print("ok")
