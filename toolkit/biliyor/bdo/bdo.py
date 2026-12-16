"""Bilmesek De Olur — unified renderer.
usage: python3 bdo.py <spec.json> <audio> <out.mp4> [--preview DIR] [--assets DIR]
Templates: vintage | navy | kinetic | genz. Timing is derived from the audio (silences + syllable alignment)."""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FT = "/usr/share/fonts/truetype/"
SERIF, SERIF_R, SERIF_I = FT + "liberation/LiberationSerif-Bold.ttf", FT + "liberation/LiberationSerif-Regular.ttf", FT + "liberation/LiberationSerif-BoldItalic.ttf"
TYPEW = FT + "dejavu/DejaVuSerif-Bold.ttf"
SANS, SANS_R = FT + "liberation/LiberationSans-Bold.ttf", FT + "liberation/LiberationSans-Regular.ttf"
DJB, DJR = FT + "dejavu/DejaVuSans-Bold.ttf", FT + "dejavu/DejaVuSans.ttf"
EMO = FT + "noto/NotoColorEmoji.ttf"
_fc, _ec, _img = {}, {}, {}
def font_path(p):
    """The Linux path if it exists; otherwise the same file name in $BDO_FONTS, ~/tools/fonts or toolkit/fonts (Windows)."""
    if os.path.exists(p): return p
    here, name = os.path.dirname(os.path.abspath(__file__)), os.path.basename(p)
    for d in (os.environ.get("BDO_FONTS"), os.path.expanduser("~/tools/fonts"), os.path.join(here, "..", "fonts"), os.path.join(here, "..", "..", "fonts")):
        if d and os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    return p
def F(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(font_path(p), max(8, int(s)))
    return _fc[k]
def emoji(ch, size):
    ch = ch.replace("️", ""); k = (ch, int(size))
    if k not in _ec:
        im = Image.new("RGBA", (180, 180), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((90, 90), ch, font=ImageFont.truetype(font_path(EMO), 109), embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox() or (0, 0, 1, 1)); s = size / max(im.size)
        _ec[k] = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    return _ec[k]
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x, c=1.9): x = max(0.0, min(1.0, x)); return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def fitfont(path, text, maxw, start, minsize=30):
    s = start
    while s > minsize and F(path, s).getlength(text) > maxw: s -= 2
    return F(path, s)
def wrap(font, text, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + ([cur] if cur else [])
def paste_alpha(im, layer, xy, a):
    if a <= 0: return
    if a < 1: layer = layer.copy(); layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(layer, (int(xy[0]), int(xy[1])))
def text_layer(text, font, fill, stroke=0, sfill=(0, 0, 0)):
    w = int(font.getlength(text) + 2 * stroke + 20); h = int(font.size * 1.5 + 2 * stroke)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((w / 2, h / 2), text, font=font, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=sfill)
    return L
def reveal(im, lines, font, y, t, delay=0.0, fill=(255, 255, 255), lh=1.2, step=0.15, stroke=0):
    for i, ln in enumerate(lines):
        p = ease((t - delay - i * step) / 0.45)
        if p > 0:
            L = text_layer(ln, font, fill, stroke); paste_alpha(im, L, (W / 2 - L.width / 2, y + i * font.size * lh - L.height / 2 + (1 - p) * 40), p)
    return y + len(lines) * font.size * lh

# ---------------------------------------------------------------- timing
VOW = set("aeıioöuüAEIİOÖUÜâîû")
def syl(w): return max(1, sum(c in VOW for c in w)) + (1.6 if re.search(r"[,.:;!?…]$", w) else 0)
def timing(audio, beats):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio]))
    log = subprocess.run(["ffmpeg", "-i", audio, "-af", "silencedetect=noise=-38dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = [(s, e) for s, e in zip(st, en)]
    s0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    s1 = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
    inner = [(s, e) for s, e in sil if s > s0 + 0.05 and e < s1 - 0.05]
    words = [b["say"].split() for b in beats]; bs = [sum(syl(w) for w in ws) for ws in words]; tot = sum(bs)
    starts, prev = [s0], s0
    for j in range(1, len(beats)):
        exp = s0 + (s1 - s0) * sum(bs[:j]) / tot
        cands = [(abs((s + e) / 2 - exp) - 1.2 * (e - s), s, e) for s, e in inner if s > prev + 0.6]
        if cands: _, s, e = min(cands); starts.append(e - 0.06); prev = e
        else: starts.append(exp); prev = exp
    ends = starts[1:] + [s1]
    wt = []
    for j, ws in enumerate(words):
        a = starts[j]; b = ends[j]
        insil = [(s, e) for s, e in inner if a + 0.1 < s and e < b - 0.05]
        b_speech = max([s for s, e in inner if a < s <= b + 0.01] + [b]) if j < len(words) - 1 else b
        sy = [syl(w) for w in ws]; tt, acc = [], 0
        for k, w in enumerate(ws):
            tt.append(a + (b_speech - a) * acc / sum(sy)); acc += sy[k]
        for k in range(1, len(ws)):  # snap word after punctuation to a nearby inner silence end
            if re.search(r"[,.:;!?…]$", ws[k - 1]):
                near = [e for s, e in insil if abs(e - tt[k]) < 0.7]
                if near: tt[k] = min(near, key=lambda e: abs(e - tt[k]))
        wt.append(tt)
    intro = next((e for s, e in inner if e < starts[1] and 0.6 < e < 2.6), s0 + 1.25)
    return dict(dur=dur, starts=starts, ends=ends, words=wt, intro=intro, end=dur + 1.0)

# ---------------------------------------------------------------- branding
class Brand:
    def __init__(self, logo, header):  # header = (cx, cy, width)
        self.logo = logo; self.header = header
    def draw(self, im, t, T):
        cx, cy, hw = self.header; intro = T["intro"]
        if t < intro + 0.35:
            p = back(t / 0.35, 2.4); grow = 0.25 + 0.75 * p
            q = ease((t - (intro - 0.05)) / 0.4)
            w = (820 * grow) * (1 - q) + hw * q
            x = W / 2 * (1 - q) + cx * q; y = 860 * (1 - q) + cy * q
            if q < 1 and t < intro:  # dim the stage while the logo is big
                im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(110 * (1 - q)))))
        elif t > T["end"] - 1.0:
            q = ease((t - (T["end"] - 1.0)) / 0.35)
            im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(150 * q))))
            w = hw * (1 - q) + 820 * q * (0.9 + 0.1 * back(q)); x = cx * (1 - q) + W / 2 * q; y = cy * (1 - q) + 860 * q
        else:
            w, x, y = hw, cx, cy
        L = self.logo.resize((max(2, int(w)), max(2, int(w * self.logo.height / self.logo.width))), Image.BILINEAR)
        im.alpha_composite(L, (int(x - L.width / 2), int(y - L.height / 2)))

# ---------------------------------------------------------------- template: VINTAGE
INK = (44, 30, 20); RED = (160, 32, 26); PAPER = (234, 218, 184)
class Vintage:
    header = (W / 2, 425, 240)
    def __init__(self, spec, T, rng=np.random.default_rng(7)):
        self.spec, self.T = spec, T
        base = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
        blot = rng.normal(0, 1, (H // 40, W // 40)).astype(np.float32)
        blot = np.array(Image.fromarray(((blot - blot.min()) / np.ptp(blot) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
        base *= (0.93 + 0.1 * blot)[..., None]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        base *= np.clip(1.08 - 0.45 * d ** 2.2, 0.45, 1.0)[..., None]
        self.paper = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
        self.grain = [np.array(Image.fromarray(rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H), Image.NEAREST), np.int16) - 128 for _ in range(6)]
        self.noise = rng.random((400, 1200)) < 0.06
    def stamp(self, im, text, cy, t, delay, angle=-5, box=True, size=96):
        p = (t - delay) / 0.35
        if p <= 0: return
        f = fitfont(SERIF, text, 820, size); sc = 1 + 0.9 * (1 - ease(p)); a = int(235 * min(1, p * 1.5))
        tw = f.getlength(text); L = Image.new("RGBA", (int(tw + 120), int(f.size * 1.9)), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        if box: ld.rectangle([8, 8, L.width - 8, L.height - 8], outline=RED + (a,), width=9)
        ld.text((L.width / 2, L.height / 2), text, font=f, fill=RED + (a,), anchor="mm")
        m = np.array(L); m[..., 3][self.noise[:m.shape[0], :m.shape[1]]] = 0; L = Image.fromarray(m)
        L = L.rotate(angle, expand=True, resample=Image.BICUBIC); L = L.resize((int(L.width * sc), int(L.height * sc)), Image.BICUBIC)
        im.alpha_composite(L, (int(W / 2 - L.width / 2), int(cy - L.height / 2)))
    def frame(self, t, bi, tb, bd):
        im = self.paper.copy(); d = ImageDraw.Draw(im); v = self.spec["beats"][bi]["v"]; k = v["k"]
        def rule(y, th=4, dbl=True):
            d.rectangle([100, y, 980, y + th], fill=INK)
            if dbl: d.rectangle([100, y + th + 8, 980, y + th + 9], fill=INK)
        rule(150); d.text((W / 2, 222), "BİLMESEK DE OLUR", font=F(SERIF, 76), fill=INK, anchor="mm"); rule(275)
        d.text((W / 2, 318), "SAYI " + self.spec["id"][:2] + "  ·  ARŞİVDEN BİR BİLGİ", font=F(SERIF_R, 32), fill=INK, anchor="mm"); rule(345, 2, False)
        d.rectangle([100, 1640, 100 + 880 * min(1, t / self.T["end"]), 1644], fill=INK)
        if k == "headline":
            f = F(SERIF, 999)
            f = min((fitfont(SERIF, ln, 900, 84) for ln in v["lines"]), key=lambda x: x.size)
            y = reveal(im, v["lines"], f, 640, tb, fill=INK)
            self.stamp(im, v["stamp"], y + 150, tb, 0.9)
        elif k == "date":
            d.text((W / 2, 610), v["label"], font=F(SERIF_I, 52), fill=INK, anchor="mm")
            n = int(max(0, tb - 0.2) / 0.08); f = fitfont(TYPEW, v["date"], 900, 110)
            d.text((W / 2, 800), v["date"][:n], font=f, fill=INK, anchor="mm")
            reveal(im, v["caption"], F(SERIF, 60), 1010, tb, delay=0.9, fill=INK, lh=1.3)
        elif k == "big":
            reveal(im, [v["pre"]], F(SERIF_I, 64), 640, tb, fill=INK)
            p = ease((tb - 0.45) / 0.5)
            if p > 0:
                f = fitfont(SERIF, v["big"], 940, 150); L = text_layer(v["big"], f, RED); sc = 1.25 - 0.25 * p
                L = L.resize((int(L.width * sc), int(L.height * sc)), Image.BICUBIC); paste_alpha(im, L, (W / 2 - L.width / 2, 840 - L.height / 2), p)
            reveal(im, wrap(F(SERIF_R, 54), v["note"], 880), F(SERIF_R, 54), 1050, tb, delay=1.0, fill=INK, lh=1.3)
        elif k == "board":
            reveal(im, [v["title"]], fitfont(SERIF, v["title"], 880, 64), 620, tb, fill=INK)
            p = ease((tb - 0.4) / 0.5)
            if p > 0:
                a = int(255 * p); x0, x1 = 110, 970; L = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                ld.rectangle([x0, 20, x1, 470], outline=INK + (a,), width=6)
                for i, (nm, val) in enumerate(v["rows"]):
                    y = 140 + i * 200; col = RED if i == v.get("hl", -1) else INK
                    ld.text((x0 + 40, y), nm, font=fitfont(SERIF, nm, 420, 64), fill=col + (a,), anchor="lm")
                    ld.text((x1 - 40, y), val, font=fitfont(TYPEW, val, 290, 96), fill=col + (a,), anchor="rm")
                    if i == 0: ld.line([x0 + 20, 245, x1 - 20, 245], fill=INK + (a,), width=2)
                paste_alpha(im, L, (0, 720 + (1 - p) * 40), 1)
        elif k == "cta":
            reveal(im, v["lines"], fitfont(SERIF, max(v["lines"], key=len), 900, 92), 650, tb, fill=INK)
            reveal(im, ["Yorumlara yaz."], F(SERIF_I, 64), 920, tb, delay=0.7, fill=INK)
            self.stamp(im, "TAKİP ET · HER GÜN 1 BİLGİ", 1170, tb, 1.4, angle=-3, size=56)
        return im
    def post(self, img, t, tb, bd, bi):
        z = 1.0 + 0.03 * (tb / max(bd, 0.1))
        cw, ch = W / z, H / z
        img = img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
        a = np.array(img, np.int16); fi = int(t * FPS)
        a += (self.grain[fi % 6] * 0.10).astype(np.int16)[..., None]
        a = (a * (1 + 0.025 * math.sin(fi * 2.1) * math.sin(fi * 0.7))).astype(np.int16)
        r = np.random.default_rng(fi)
        if r.random() < 0.18: x = int(r.integers(80, W - 80)); a[:, x:x + 2] -= 45
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- template: NAVY card
NBG, NBG2, YEL, WHT, MUT, NRED = (12, 20, 36), (22, 34, 58), (255, 201, 51), (245, 247, 250), (150, 165, 190), (200, 40, 60)
class Navy:
    header = (W / 2, 250, 300)
    def __init__(self, spec, T):
        self.spec, self.T = spec, T
        bg = Image.new("RGBA", (W, H), NBG + (255,)); d = ImageDraw.Draw(bg)
        for i in range(-H, W + H, 160): d.polygon([(i, 0), (i + 60, 0), (i + 60 - H * 0.35, H), (i - H * 0.35, H)], fill=NBG2)
        self.bg = bg
    def frame(self, t, bi, tb, bd):
        im = self.bg.copy(); d = ImageDraw.Draw(im); v = self.spec["beats"][bi]["v"]; k = v["k"]
        d.rectangle([80, 120, W - 80, 128], fill=(40, 52, 78)); d.rectangle([80, 120, 80 + (W - 160) * min(1, t / self.T["end"]), 128], fill=YEL)
        d.text((W / 2, 1560), "#" + self.spec["id"][:2] + "  ·  " + self.spec.get("tag", ""), font=F(SANS, 34), fill=MUT, anchor="mm")
        if k == "text":
            reveal(im, wrap(F(SANS, 58), v["pre"], 900), F(SANS, 58), 600, tb, fill=MUT)
            y = 780
            if v.get("strike"):
                p = ease((tb - 0.3) / 0.4)
                if p > 0:
                    f = F(SANS, 96); tw = f.getlength(v["strike"])
                    d.text((W / 2, y), v["strike"], font=f, fill=MUT, anchor="mm")
                    s = ease((tb - 0.7) / 0.3)
                    if s > 0: d.line([W / 2 - tw / 2 - 20, y + 6, W / 2 - tw / 2 - 20 + (tw + 40) * s, y - 6], fill=NRED, width=14)
                y += 170; dl = 1.0
            else: dl = 0.35
            p = ease((tb - dl) / 0.45)
            if p > 0:
                lines = wrap(fitfont(SANS, v["main"], 2000, 130), v["main"], 940)
                f = min((fitfont(SANS, ln, 940, 130) for ln in lines), key=lambda x: x.size)
                for i, ln in enumerate(lines):
                    L = text_layer(ln, f, YEL); sc = 1.3 - 0.3 * back(p)
                    L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc))), Image.BILINEAR)
                    paste_alpha(im, L, (W / 2 - L.width / 2, y + 60 + i * f.size * 1.15 - L.height / 2), min(1, p * 1.5))
                y += 60 + len(lines) * f.size * 1.15
            if v.get("sub"): reveal(im, [v["sub"]], F(SANS, 60), y + 70, tb, delay=dl + 0.5, fill=WHT)
        elif k == "counter":
            reveal(im, [v["pre"]], F(SANS, 60), 620, tb, fill=MUT)
            p = ease((tb - 0.15) / 1.3); val = v["from"] + (v["to"] - v["from"]) * p
            s = v["fmt"].format(val).replace(",", "X").replace(".", ",").replace("X", ".")
            d.text((W / 2, 860), s, font=fitfont(SANS, s, 960, 220), fill=YEL, anchor="mm")
            reveal(im, [v["sub"]], F(SANS, 56), 1060, tb, delay=1.2, fill=WHT)
        elif k == "score":
            p = ease((tb - 0.2) / 0.5)
            if p > 0:
                cw, ch, gy = 400, 380, 640
                for i, (nm, sc) in enumerate([v["a"], v["b"]]):
                    x = 70 + i * (cw + 140); col = (255, 214, 0) if i == 0 else (235, 235, 240)
                    C = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(C)
                    cd.rounded_rectangle([0, 0, cw, ch], 36, fill=col + (255,))
                    if i == 0: cd.rectangle([0, ch - 34, cw, ch - 16], fill=(20, 40, 110))
                    cd.text((cw / 2, 140), sc, font=F(SANS, 180), fill=NBG, anchor="mm")
                    cd.text((cw / 2, 300), nm, font=fitfont(SANS, nm, cw - 40, 46), fill=NBG, anchor="mm")
                    paste_alpha(im, C, (x, gy + (1 - p) * 120), p)
                d.text((W / 2, gy + 190), "–", font=F(SANS, 100), fill=WHT, anchor="mm")
            reveal(im, [v.get("note", "21 Mayıs 2017 · İstanbul")], fitfont(SANS, v.get("note", "21 Mayıs 2017 · İstanbul"), 940, 52), 1160, tb, delay=0.9, fill=MUT)
        elif k == "rank":
            reveal(im, [v["pre"]], fitfont(SANS, v["pre"], 940, 60), 600, tb, fill=MUT)
            for i, nm in enumerate(v["rows"]):
                p = ease((tb - 0.25 - i * 0.45) / 0.5)
                if p <= 0: continue
                y = 760 + i * 190; top = i == 0
                L = Image.new("RGBA", (W, 170), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                ld.rounded_rectangle([90, 10, W - 90, 160], 34, fill=(YEL if top else (30, 44, 72)) + (255,))
                ld.text((170, 85), str(i + 1), font=F(SANS, 90), fill=NBG if top else YEL, anchor="mm")
                ld.text((250, 85), nm, font=fitfont(SANS, nm, 700, 70), fill=NBG if top else WHT, anchor="lm")
                paste_alpha(im, L, ((1 - p) * 160, y - 85), p)
        elif k == "bars":
            reveal(im, [v["pre"]], F(SANS, 56), 600, tb, fill=MUT)
            mx = max(r[1] for r in v["rows"])
            for i, (nm, val) in enumerate(v["rows"]):
                p = ease((tb - 0.3 - i * 0.35) / 0.7); y = 760 + i * 190
                d.text((110, y - 50), nm, font=F(SANS, 50), fill=WHT, anchor="lm")
                d.rounded_rectangle([110, y, 110 + max(30, 760 * val / mx * p), y + 80], 20, fill=YEL if i == 0 else (90, 110, 150))
                if p > 0.1: d.text((130 + 760 * val / mx * p, y + 40), f"{val * p:.2f}".replace(".", ","), font=F(SANS, 50), fill=WHT, anchor="lm")
        elif k == "flow":
            top, bot = 700, 1060; d.rounded_rectangle([90, top - 40, 990, bot + 120], 40, fill=(18, 60, 120))
            d.rectangle([90, (top + bot) / 2 + 20, 990, bot + 120], fill=(10, 35, 80))
            d.text((140, top - 110), "KARADENİZ", font=F(SANS, 48), fill=WHT, anchor="lm"); d.text((940, top - 110), "MARMARA", font=F(SANS, 48), fill=WHT, anchor="rm")
            d.text((W / 2, top - 5), "YÜZEY: az tuzlu →", font=F(SANS, 46), fill=YEL, anchor="mm")
            for j in range(7):
                x = 130 + ((j * 130 + tb * 260) % 780); d.polygon([(x, top + 70), (x + 70, top + 95), (x, top + 120)], fill=YEL)
            if v["show"] == "both":
                p = ease((tb - 0.3) / 0.5)
                d.text((W / 2, bot + 70), "← DİP: daha tuzlu", font=F(SANS, 46), fill=(120, 200, 255) + (int(255 * p),), anchor="mm")
                for j in range(7):
                    x = 950 - ((j * 130 + tb * 200) % 780); d.polygon([(x, bot - 10), (x - 70, bot + 15), (x, bot + 40)], fill=(120, 200, 255, int(255 * p)))
            reveal(im, ["İstanbul Boğazı"], F(SANS, 52), 1330, tb, fill=MUT)
        elif k == "cta":
            reveal(im, v["lines"], fitfont(SANS, max(v["lines"], key=len), 940, 86), 640, tb, fill=WHT)
            reveal(im, ["Yorumlara yaz 👇".replace(" 👇", "")], F(SANS, 58), 900, tb, delay=0.6, fill=YEL)
            p = ease((tb - 1.1) / 0.5)
            if p > 0:
                f = F(SANS, 50); txt = "Takip et · Her gün 1 bilgi"; tw = f.getlength(txt)
                L = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                ld.rounded_rectangle([(W - tw) / 2 - 50, 40, (W + tw) / 2 + 50, 150], 55, outline=YEL, width=6)
                ld.text((W / 2, 95), txt, font=f, fill=WHT, anchor="mm"); paste_alpha(im, L, (0, 1040), p)
        return im
    def post(self, img, t, tb, bd, bi): return img

# ---------------------------------------------------------------- template: KINETIC
KCOL = [((14, 14, 18), (255, 212, 0)), ((12, 52, 140), (255, 212, 0)), ((18, 18, 22), (255, 70, 70)), ((88, 26, 139), (255, 212, 0)), ((16, 16, 20), (0, 224, 255)), ((200, 16, 46), (255, 255, 255))]
class Kinetic:
    header = (W / 2, 250, 300)
    def __init__(self, spec, T):
        self.spec, self.T = spec, T; self.chunks = []
        for bi, b in enumerate(spec["beats"]):
            wt = T["words"][bi]; idx = 0
            for part in b["show"].split("|"):
                ch = []
                for tok in part.split():
                    hl = tok.endswith("*") or "*~" in tok; base = tok.replace("*", ""); n = 1
                    if "~" in base: base, n = base.split("~"); n = int(n)
                    ch.append((wt[min(idx, len(wt) - 1)], base, hl, bi)); idx += n
                if ch: self.chunks.append(ch)
    def frame(self, t, bi, tb, bd):
        bg, acc = KCOL[bi % len(KCOL)] if bi < len(self.spec["beats"]) - 1 else KCOL[5]
        im = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(im)
        band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(band); off = (t * 120) % 600
        for k in range(-2, 5):
            x = k * 600 + off; bd_.polygon([(x, 0), (x + 180, 0), (x + 180 - 700, H), (x - 700, H)], fill=(255, 255, 255, 9))
        im.alpha_composite(band)
        prop = self.spec["beats"][bi].get("prop", ""); p = min(1, tb / 0.6); cy = 1420 - 30 * math.sin(tb * 0.8)
        if prop == "bubble":
            L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
            ld.rounded_rectangle([W / 2 - 260, cy - 170, W / 2 + 260, cy + 130], 60, fill=acc + (int(55 * p),))
            ld.polygon([(W / 2 - 120, cy + 120), (W / 2 - 200, cy + 230), (W / 2 - 30, cy + 125)], fill=acc + (int(55 * p),)); im.alpha_composite(L)
        elif prop and ord(prop[0]) > 0x2000:
            e = emoji(prop, 360).copy(); e.putalpha(e.split()[3].point(lambda a: int(a * 0.35 * p))); im.alpha_composite(e, (int(W / 2 - e.width / 2), int(cy - e.height / 2)))
        elif prop:
            L = text_layer(prop, fitfont(SANS, prop, 900, 400), acc); paste_alpha(im, L, (W / 2 - L.width / 2, cy - L.height / 2), 0.22 * p)
        d.rectangle([90, 120, W - 90, 128], fill=(255, 255, 255, 50)); d.rectangle([90, 120, 90 + (W - 180) * min(1, t / self.T["end"]), 128], fill=acc)
        if t >= self.T["intro"] - 0.1:
            ci = max([i for i, c in enumerate(self.chunks) if c[0][0] <= t + 0.05] or [0]); ch = self.chunks[ci]
            for size in (150, 135, 120, 108, 96, 86, 76):
                f = F(SANS, size); sp = size * 0.28; lines, cur, cw = [], [], 0
                for i, (_, w, _, _) in enumerate(ch):
                    ww = f.getlength(w)
                    if cur and cw + sp + ww > 960: lines.append(cur); cur, cw = [i], ww
                    else: cur.append(i); cw += (sp if len(cur) > 1 else 0) + ww
                lines.append(cur)
                if len(lines) <= 2 and all(f.getlength(c[1]) <= 960 for c in ch): break
            lh = size * 1.12; y0 = 900 - (len(lines) - 1) * lh / 2
            for li, idxs in enumerate(lines):
                ws = [f.getlength(ch[i][1]) for i in idxs]; x = (W - sum(ws) - sp * (len(idxs) - 1)) / 2
                for i, ww in zip(idxs, ws):
                    ts, w, hl, _ = ch[i]
                    if t + 0.05 >= ts:
                        sc = 0.55 + 0.45 * back((t + 0.05 - ts) / 0.22); ff = F(SANS, size * sc); cx, cy2 = x + ww / 2, y0 + li * lh
                        if hl:
                            bw = ff.getlength(w) + 36; d.rounded_rectangle([cx - bw / 2, cy2 - ff.size * 0.62, cx + bw / 2, cy2 + ff.size * 0.58], 18, fill=acc)
                            d.text((cx, cy2), w, font=ff, fill=bg, anchor="mm")
                        else: d.text((cx, cy2), w, font=ff, fill=(255, 255, 255), anchor="mm", stroke_width=max(2, ff.size // 18), stroke_fill=(0, 0, 0))
                    x += ww + sp
        return im
    def post(self, img, t, tb, bd, bi):
        if bi and tb < 0.12: img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.5 * (1 - tb / 0.12))
        if bi and tb < 0.25:
            a = 14 * (1 - tb / 0.25); img = img.transform((W, H), Image.AFFINE, (1, 0, int(a * math.sin(tb * 90)), 0, 1, int(a * math.cos(tb * 70))), fillcolor=(0, 0, 0))
        return img

# ---------------------------------------------------------------- template: GENZ DM
LIME, GINK, PINK = (198, 255, 61), (20, 16, 32), (255, 61, 139)
class GenZ:
    header = (W / 2, 1760, 10)  # logo hides in the corner (avatar is the mascot) — only intro/outro use the big logo
    PX0, PX1, PY0, PY1 = 70, 1010, 190, 1600
    def __init__(self, spec, T, mascot):
        self.spec, self.T, self.mascot = spec, T, mascot
        yy = np.linspace(0, 1, H)[:, None, None]
        self.grad = Image.fromarray(((np.array([24, 12, 48]) * (1 - yy) + np.array([88, 34, 190]) * yy) * np.ones((1, W, 1))).astype(np.uint8)).convert("RGBA")
        def blob(r, col):
            im = Image.new("RGBA", (r * 4, r * 4), col + (0,)); ImageDraw.Draw(im).ellipse([r, r, r * 3, r * 3], fill=col + (110,)); return im.filter(ImageFilter.GaussianBlur(r // 2))
        self.blobs = [(blob(260, PINK), 0.13, 0.0), (blob(220, LIME), 0.09, 2.0), (blob(300, (0, 200, 255)), 0.07, 4.0)]
        st, en = T["starts"], T["ends"]; self.msgs, self.stk = [], []
        for bi, b in enumerate(spec["beats"]):
            t0 = T["intro"] if bi == 0 else st[bi]
            self.msgs.append((t0, "L", b["msg"][0], b["msg"][1]))
            for off, side, txt, em in b.get("after", []): self.msgs.append((max(t0 + 0.8, en[bi] - 0.3), side, txt, em))
            if b.get("sticker"): self.stk.append((max(t0 + 0.4, en[bi] - 1.35), 1.2, b["sticker"][1], b["sticker"][2]))
        self.msgs.sort(key=lambda m: m[0]); self.bub = [self.bubble(s, tx, e) for _, s, tx, e in self.msgs]
        self.CT, self.CB = self.PY0 + 170, self.PY1 - 150
    def bubble(self, side, text, emo, BW=760, FS=50, PAD=30):
        f = F(DJB, FS); lines = wrap(f, text, BW - 2 * PAD - 10); ew = int(FS * 1.15) + 10
        last = f.getlength(lines[-1])
        if emo and last + ew > BW - 2 * PAD: lines.append(""); last = 0
        w = int(max(max(f.getlength(l) for l in lines), last + (ew if emo else 0)) + 2 * PAD); lh = int(FS * 1.32); h = lh * len(lines) + 2 * PAD - 8
        bg = (255, 255, 255) if side == "L" else LIME; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=bg + (255,))
        dd.rectangle([0, h - 40, 40, h - 1] if side == "L" else [w - 40, h - 40, w - 1, h - 1], fill=bg + (255,))
        for i, l in enumerate(lines): dd.text((PAD, PAD + i * lh - 4), l, font=f, fill=GINK)
        if emo: im.alpha_composite(emoji(emo, int(FS * 1.15)), (int(PAD + last + (10 if last else 0)), int(PAD + (len(lines) - 1) * lh - 6)))
        return im
    def frame(self, t, bi, tb, bd):
        im = self.grad.copy()
        for b, sp, ph in self.blobs: im.alpha_composite(b, (int(W / 2 + 380 * math.sin(t * sp * 3 + ph) - b.width / 2), int(H / 2 + 600 * math.cos(t * sp * 2 + ph) - b.height / 2)))
        d = ImageDraw.Draw(im); P0, P1, Q0, Q1 = self.PX0, self.PX1, self.PY0, self.PY1
        d.rounded_rectangle([90, 120, W - 90, 130], 5, fill=(255, 255, 255, 60)); d.rounded_rectangle([90, 120, 90 + (W - 180) * min(1, t / self.T["end"]), 130], 5, fill=LIME)
        pn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pn)
        pd.rounded_rectangle([P0, Q0, P1, Q1], 64, fill=(255, 255, 255, 38), outline=(255, 255, 255, 90), width=3); pd.line([P0 + 30, Q0 + 150, P1 - 30, Q0 + 150], fill=(255, 255, 255, 70), width=2)
        im.alpha_composite(pn); d = ImageDraw.Draw(im)
        cx, cy = P0 + 95, Q0 + 75; im.alpha_composite(self.mascot.resize((110, 110), Image.LANCZOS), (int(cx - 55), int(cy - 55)))
        d.text((cx + 75, cy - 22), "bilmesek de olur", font=F(DJB, 42), fill=(255, 255, 255), anchor="lm")
        d.ellipse([cx + 77, cy + 18, cx + 95, cy + 36], fill=(60, 230, 120)); d.text((cx + 105, cy + 27), "çevrimiçi", font=F(DJR, 32), fill=(230, 225, 255), anchor="lm")
        iy = Q1 - 80; d.rounded_rectangle([P0 + 30, iy - 45, P1 - 140, iy + 45], 45, fill=(255, 255, 255, 230)); d.text((P0 + 70, iy), "mesaj yaz...", font=F(DJR, 36), fill=(140, 130, 160), anchor="lm")
        d.ellipse([P1 - 120, iy - 45, P1 - 30, iy + 45], fill=LIME); d.polygon([(P1 - 95, iy - 22), (P1 - 48, iy), (P1 - 95, iy + 22), (P1 - 85, iy)], fill=GINK)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); y = self.CB
        if any(m[1] == "L" and 0 < m[0] - t < 0.45 for m in self.msgs):
            ti = Image.new("RGBA", (170, 96), (0, 0, 0, 0)); td = ImageDraw.Draw(ti); td.rounded_rectangle([0, 0, 169, 95], 40, fill=(255, 255, 255, 255)); td.rectangle([0, 56, 40, 95], fill=(255, 255, 255, 255))
            for k in range(3): o = 9 * math.sin(t * 12 - k * 0.9); td.ellipse([26 + k * 38, 36 - o, 50 + k * 38, 60 - o], fill=(150, 140, 170))
            y -= 96; layer.alpha_composite(ti, (P0 + 40, int(y))); y -= 22
        for i in reversed(range(len(self.msgs))):
            ts, side, _, _ = self.msgs[i]
            if t < ts: continue
            b = self.bub[i]; grow = ease((t - ts) / 0.22); y -= (b.height + 22) * grow
            if y + b.height < self.CT - 400: break
            sc = 0.55 + 0.45 * back((t - ts) / 0.32)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BILINEAR) if abs(sc - 1) > 0.001 else b
            x = P0 + 40 if side == "L" else P1 - 40 - b.width; ax = x if side == "L" else x + b.width - bb.width
            layer.alpha_composite(bb, (int(ax), int(y + b.height - bb.height)))
        mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask); md.rectangle([0, self.CT, W, self.CB + 5], fill=255)
        for k in range(60): md.line([0, self.CT + k, W, self.CT + k], fill=int(255 * k / 60))
        a = np.minimum(np.array(layer.split()[3]), np.array(mask)); layer.putalpha(Image.fromarray(a)); im.alpha_composite(layer)
        for st, du, txt, em in self.stk:
            if st <= t < st + du:
                p = (t - st) / 0.28; out = ease((t - (st + du - 0.25)) / 0.25); f = F(DJB, 92); tw = f.getlength(txt)
                s = Image.new("RGBA", (int(tw + 220), 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
                sd.rounded_rectangle([12, 18, s.width - 4, s.height - 4], 46, fill=(0, 0, 0, 110)); sd.rounded_rectangle([0, 0, s.width - 16, s.height - 22], 46, fill=LIME + (255,))
                sd.text((45, 89), txt, font=f, fill=GINK, anchor="lm"); s.alpha_composite(emoji(em, 96), (int(55 + tw), 41))
                sc = (0.3 + 0.7 * back(p, 2.6)) * (1 - 0.4 * out); s = s.rotate(-6, expand=True, resample=Image.BICUBIC)
                s = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))), Image.BILINEAR); paste_alpha(im, s, (W / 2 - s.width / 2, 830 - s.height / 2), 1 - out)
        return im
    def post(self, img, t, tb, bd, bi):
        for st, du, *_ in self.stk:
            if 0 <= t - st < 0.2: img = img.transform((W, H), Image.AFFINE, (1, 0, int(10 * math.sin(t * 95)), 0, 1, int(8 * math.cos(t * 80))), fillcolor=(24, 12, 48))
        return img

# ---------------------------------------------------------------- template: PLAYER CARD (kart)
ARC = FT + "google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
if not os.path.exists(ARC): ARC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "arc.ttf")
GOLD, GOLD2, GBRN, GBRN2, KRED = (232, 190, 90), (255, 226, 140), (40, 32, 18), (62, 48, 24), (220, 40, 60)
class Kart:
    header = (W / 2, 250, 300)
    CW, CH, CX, CY = 620, 880, W / 2, 1000
    def __init__(self, spec, T):
        self.spec, self.T = spec, T; c = spec["card"]
        bg = Image.new("RGB", (W, H), (10, 12, 18)); d = ImageDraw.Draw(bg)
        for x in range(-200, W + 200, 180): d.polygon([(W / 2, -200), (x, H), (x + 90, H)], fill=(22, 26, 38))
        glow = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(glow).ellipse([140, 520, 940, 1400], fill=(120, 90, 30))
        glow = glow.filter(ImageFilter.GaussianBlur(160)); self.bg = Image.blend(bg, Image.composite(glow, bg, glow.convert("L")), 0.9).convert("RGBA")
        cw, ch = self.CW, self.CH; base = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); bd = ImageDraw.Draw(base)
        pts = [(60, 0), (cw - 60, 0), (cw, 60), (cw, ch - 110), (cw / 2, ch), (0, ch - 110), (0, 60)]
        bd.polygon(pts, fill=GOLD); bd.polygon([(p[0] * 0.94 + cw * 0.03, p[1] * 0.95 + ch * 0.025) for p in pts], fill=GBRN)
        bd.polygon([(p[0] * 0.9 + cw * 0.05, p[1] * 0.91 + ch * 0.045) for p in pts], fill=GBRN2)
        sx = cw / 2 + 85
        bd.ellipse([sx - 65, 150, sx + 65, 280], fill=(25, 20, 12)); bd.rounded_rectangle([sx - 145, 270, sx + 145, 460], 90, fill=(25, 20, 12))
        bd.text((sx, 370), c.get("num", ""), font=F(ARC, 90), fill=GBRN2, anchor="mm")
        bd.text((cw / 2, 520), c["name"], font=fitfont(ARC, c["name"], cw - 140, 78), fill=GOLD2, anchor="mm")
        bd.line([(90, 575), (cw - 90, 575)], fill=GOLD, width=3)
        self.base, self.mask = base, base.split()[3]
        self.first = next((i for i, b in enumerate(spec["beats"]) if b["v"]["k"] == "card"), 0)
    @staticmethod
    def count(s, p):
        if re.fullmatch(r"\d{1,3}(\.\d{3})*", s):
            n = int(s.replace(".", "")); v = int(round(n * p)); out = f"{v:,}".replace(",", ".")
            return out
        return s
    def card(self, bi, tb, v):
        prev = self.spec["beats"][bi - 1]["v"] if bi > 0 else {}
        L = self.base.copy(); d = ImageDraw.Draw(L)
        big = v.get("big")
        if big:
            changed = prev.get("big") != big; p = ease((tb - 0.15) / 1.1) if changed else 1
            s = self.count(big[0], p); f = fitfont(ARC, big[0], 225, 120)
            d.text((95, 128), s, font=f, fill=GOLD2, anchor="lm"); d.text((100, 128 + f.size * 0.75), big[1], font=fitfont(ARC, big[1], 230, 46), fill=GOLD, anchor="lm")
        n = v.get("n", 0); pn = prev.get("n", 0) if prev.get("k") == "card" else 0
        for i, (val, lab) in enumerate(self.spec["card"]["stats"][:n]):
            y = 612 + i * 54; q = ease((tb - 0.25) / 0.5) if i >= pn else 1
            if q <= 0: continue
            a = int(255 * q); vs = self.count(val, ease((tb - 0.25) / 0.9)) if i >= pn else val
            d.text((self.CW / 2 - 20 + (1 - q) * 60, y), vs, font=fitfont(ARC, val, 200, 46), fill=GOLD2 + (a,), anchor="rm")
            d.text((self.CW / 2 + (1 - q) * 60, y + 4), lab, font=fitfont(SANS, lab, 210, 32), fill=GOLD + (a,), anchor="lm")
        # shimmer
        ph = ((tb + bi * 0.7) % 3.2) / 1.1
        if ph < 1:
            sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); x = -300 + ph * (self.CW + 600)
            ImageDraw.Draw(sh).polygon([(x, 0), (x + 90, 0), (x - 160, self.CH), (x - 250, self.CH)], fill=(255, 245, 210, 70))
            sh.putalpha(Image.fromarray(np.minimum(np.array(sh.split()[3]), np.array(self.mask)))); L.alpha_composite(sh)
        return L
    def frame(self, t, bi, tb, bd):
        im = self.bg.copy(); d = ImageDraw.Draw(im); v = self.spec["beats"][bi]["v"]; k = v["k"]
        d.rectangle([80, 120, W - 80, 128], fill=(40, 44, 60)); d.rectangle([80, 120, 80 + (W - 160) * min(1, t / self.T["end"]), 128], fill=GOLD)
        if k == "intro":
            reveal(im, wrap(F(SANS, 60), v["pre"], 900), F(SANS, 60), 660, tb, fill=(170, 175, 190))
            p = ease((tb - 0.35) / 0.45)
            if p > 0:
                lines = wrap(F(ARC, 110), v["main"], 940); f = min((fitfont(ARC, ln, 940, 110) for ln in lines), key=lambda x: x.size)
                for i, ln in enumerate(lines):
                    Lt = text_layer(ln, f, GOLD2); sc = 1.3 - 0.3 * back(p)
                    Lt = Lt.resize((max(1, int(Lt.width * sc)), max(1, int(Lt.height * sc))), Image.BILINEAR)
                    paste_alpha(im, Lt, (W / 2 - Lt.width / 2, 860 + i * f.size * 1.2 - Lt.height / 2), min(1, p * 1.5))
                y = 860 + len(lines) * f.size * 1.2
            else: y = 1000
            if v.get("sub"): reveal(im, [v["sub"]], F(SANS, 58), y + 60, tb, delay=0.9, fill=WHT)
        elif k == "card":
            L = self.card(bi, tb, v)
            fl = ease(tb / 0.55) if bi == self.first else 1
            ang = -4 + 1.2 * math.sin(tb * 1.3) + (1 - fl) * 25
            if fl < 1: L = L.resize((max(2, int(L.width * max(0.04, fl))), L.height), Image.BILINEAR)
            R = L.rotate(ang, resample=Image.BICUBIC, expand=True); fy = 8 * math.sin(tb * 1.7)
            sh = Image.new("RGBA", R.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), mask=R.split()[3]); sh = sh.resize((R.width // 4, R.height // 4)).filter(ImageFilter.GaussianBlur(6)).resize(R.size)
            im.alpha_composite(sh, (int(self.CX - R.width / 2 + 18), int(self.CY - R.height / 2 + 40 + fy)))
            im.alpha_composite(R, (int(self.CX - R.width / 2), int(self.CY - R.height / 2 + fy)))
            if v.get("badge"):
                p = (tb - 0.7) / 0.35
                if p > 0:
                    f = fitfont(ARC, v["badge"], 700, 58); tw = f.getlength(v["badge"])
                    B = Image.new("RGBA", (int(tw + 140), 120), (0, 0, 0, 0)); bdd = ImageDraw.Draw(B)
                    bdd.rounded_rectangle([0, 0, B.width - 1, 119], 60, fill=KRED + (255,)); bdd.text((B.width / 2, 60), v["badge"], font=f, fill=(255, 255, 255), anchor="mm")
                    sc = 0.4 + 0.6 * back(min(1, p), 2.4); B = B.resize((max(1, int(B.width * sc)), max(1, int(B.height * sc))), Image.BILINEAR)
                    paste_alpha(im, B, (W / 2 - B.width / 2, 1600 - B.height / 2), min(1, p * 2))
            if v.get("cap"): reveal(im, wrap(F(SANS, 46), v["cap"], 900), F(SANS, 46), 1720, tb, delay=1.0, fill=(230, 230, 235), lh=1.25)
        elif k == "cta":
            reveal(im, v["lines"], fitfont(ARC, max(v["lines"], key=len), 940, 96), 700, tb, fill=GOLD2)
            reveal(im, ["Yorumlara yaz"], F(SANS, 60), 1000, tb, delay=0.6, fill=WHT)
            p = ease((tb - 1.1) / 0.5)
            if p > 0:
                f = F(SANS, 50); txt = "Takip et · Her gün 1 bilgi"; tw = f.getlength(txt)
                Lc = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(Lc)
                ld.rounded_rectangle([(W - tw) / 2 - 50, 40, (W + tw) / 2 + 50, 150], 55, outline=GOLD, width=6)
                ld.text((W / 2, 95), txt, font=f, fill=WHT, anchor="mm"); paste_alpha(im, Lc, (0, 1130), p)
        return im
    def post(self, img, t, tb, bd, bi):
        if bi and tb < 0.15 and self.spec["beats"][bi]["v"]["k"] != "card" or (bi == self.first and tb < 0.15):
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 236, 180)), 0.45 * (1 - tb / 0.15))
        return img

# ---------------------------------------------------------------- main
def main():
    spec = json.load(open(sys.argv[1])); audio, out = sys.argv[2], sys.argv[3]
    assets = sys.argv[sys.argv.index("--assets") + 1] if "--assets" in sys.argv else "assets"
    prev = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    tpl = spec["tpl"]; T = timing(audio, spec["beats"]); json.dump(T, open(out + ".timing.json", "w"))
    logo = Image.open(f"{assets}/logo-{ {'kinetic': 'genz', 'genz': 'genz', 'kart': 'navy'}.get(tpl, tpl) }.png").convert("RGBA")
    R = {"vintage": lambda: Vintage(spec, T), "navy": lambda: Navy(spec, T), "kinetic": lambda: Kinetic(spec, T), "kart": lambda: Kart(spec, T),
         "genz": lambda: GenZ(spec, T, Image.open(f"{assets}/mascot-genz.png").convert("RGBA"))}[tpl]()
    brand = Brand(logo, R.header)
    starts = [0.0] + T["starts"][1:]; ends = starts[1:] + [T["end"]]
    def frame(t):
        bi = max(i for i in range(len(starts)) if starts[i] <= t + 1e-6); tb = t - starts[bi]; bd = ends[bi] - starts[bi]
        if bi == 0: tb = t - T["intro"] + 0.1
        im = R.frame(t, bi, max(0, tb), bd)
        if tpl == "genz" and not (t < T["intro"] + 0.35 or t > T["end"] - 1.0): pass
        else: brand.draw(im, t, T)
        img = R.post(im.convert("RGB"), t, max(0, tb), bd, bi)
        if bi and tb < 0.18 and tpl in ("vintage", "navy"): img = Image.blend(Image.new("RGB", (W, H), (234, 218, 184) if tpl == "vintage" else NBG), img, tb / 0.18)
        return img
    if prev:
        os.makedirs(prev, exist_ok=True)
        for bi in range(len(starts)): frame(min(ends[bi] - 0.3, starts[bi] + 2.2)).save(f"{prev}/p{bi}.png")
        frame(0.6).save(f"{prev}/intro.png"); frame(T["end"] - 0.2).save(f"{prev}/outro.png"); print(json.dumps(T)); return
    files = []
    for bi in range(len(starts)):
        fn = f"{out}.s{bi}.mp4"; tmp = fn[:-4] + ".part.mp4"
        if os.path.exists(fn): files.append(fn); continue
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for fi in range(int(round(starts[bi] * FPS)), int(round(ends[bi] * FPS))): p.stdin.write(frame(fi / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(tmp, fn); files.append(fn)
    with open(out + ".txt", "w") as f: f.writelines(f"file '{os.path.abspath(x)}'\n" for x in files)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out + ".v.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out + ".v.mp4", "-i", audio, "-filter_complex",
                    "[1:a]loudnorm=I=-14:TP=-1.5,apad,aformat=sample_rates=48000:channel_layouts=stereo[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".a.mp4"], check=True)
    os.replace(out + ".a.mp4", out)
    for x in files + [out + ".v.mp4", out + ".txt"]: os.remove(x)

if __name__ == "__main__": main()
