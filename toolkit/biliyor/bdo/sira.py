"""'Sıra dışı yerler' template: full-bleed real footage, serif hook, pin tag,
karaoke captions, per-topic overlays (depth gauge, counters, binary CTA)."""
import json, os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/mnt/skills/examples/canvas-design/canvas-fonts/"
SERIF = FD + "Lora-Bold.ttf"
SANS = FD + "BricolageGrotesque-Bold.ttf"
YEL = (255, 214, 10)


def font_path(p):
    """The original path if it exists; otherwise the same file name in $BDO_FONTS, ~/tools/fonts or toolkit/fonts (Windows)."""
    if os.path.exists(p):
        return p
    here, name = os.path.dirname(os.path.abspath(__file__)), os.path.basename(p)
    for d in (os.environ.get("BDO_FONTS"), os.path.expanduser("~/tools/fonts"),
              os.path.join(here, "..", "..", "fonts"), os.path.join(here, "..", "fonts")):
        if d and os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    return p


def F(p, s):
    return ImageFont.truetype(font_path(p), s)


def up(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def ease(x):
    x = max(0, min(1, x))
    return 1 - (1 - x) ** 3


class Clip:
    """Streams frames of a source video scaled to cover a slightly larger canvas."""

    def __init__(self, path, start, zoom=(1.0, 1.12), pan=(0, 0), loop=True):
        self.zoom, self.pan = zoom, pan
        cw, ch = int(W * 1.16), int(H * 1.16)
        self.cw, self.ch = cw, ch
        self.p = subprocess.Popen(
            ["ffmpeg", "-v", "error"] + (["-stream_loop", "3"] if loop else []) + ["-ss", str(start), "-i", path,
             "-vf", f"scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch},fps={FPS}",
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def frame(self, u):
        b = self.p.stdout.read(self.cw * self.ch * 3)
        if len(b) == self.cw * self.ch * 3:
            self.last = Image.frombytes("RGB", (self.cw, self.ch), b)
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * u
        vw, vh = self.cw / 1.16 / z * 1.0, self.ch / 1.16 / z
        cx = self.cw / 2 + self.pan[0] * u * (self.cw - vw) / 2
        cy = self.ch / 2 + self.pan[1] * u * (self.ch - vh) / 2
        box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
        return self.last.resize((W, H), Image.BILINEAR, box=box)

    def close(self):
        self.p.kill()


def shade():
    a = np.zeros((H, W), np.float32)
    y = np.arange(H)[:, None]
    a += np.clip((520 - y) / 520, 0, 1) * 150
    a += np.clip((y - 1180) / 740, 0, 1) * 200
    m = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    blk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    blk.putalpha(m)
    return blk


SH = shade()


def text_c(d, y, s, f, fill, stroke=0, sc=(0, 0, 0)):
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)


def pin(d, x, y, r, col):
    # map pin drawn as shapes
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.polygon([(x - r * 0.82, y + r * 0.5), (x + r * 0.82, y + r * 0.5), (x, y + r * 2.1)], fill=col)
    d.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=(20, 20, 20))


def hook(im, t, lines, place, t_out):
    if t > t_out + 0.4:
        return
    a = ease(t / 0.35) * (1 - ease((t - t_out) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fs = 112
    while max(d.textlength(l, font=F(SERIF, fs)) for l in lines) > W - 100:
        fs -= 4
    f = F(SERIF, fs)
    y = 330
    for i, ln in enumerate(lines):
        k = ease((t - i * 0.12) / 0.4)
        yy = y + (1 - k) * 40
        text_c(d, yy, ln, f, (255, 255, 255, int(255 * a * k)), 4, (0, 0, 0, int(160 * a * k)))
        y += 132
    fp = F(SANS, 58)
    tw = d.textlength(place, font=fp)
    x0 = (W - tw - 70) / 2
    k = ease((t - 0.5) / 0.35)
    col = (*YEL, int(255 * a * k))
    pin(d, x0 + 22, y + 46, 19, col)
    d.text((x0 + 62, y + 22), place, font=fp, fill=col, stroke_width=3, stroke_fill=(0, 0, 0, int(170 * a * k)))
    im.alpha_composite(lay)


def karaoke(im, t, words, groups, y=1430):
    g = next((g for g in groups if g[0] <= t < g[1] + 0.25), None)
    if not g:
        return
    ws = [w for w in words if g[0] - 0.01 <= w[1] < g[1]]
    if not ws:
        return
    f = F(SANS, 64)
    d = ImageDraw.Draw(im)
    toks = [up(w[0]) for w in ws]
    sp = d.textlength(" ", font=f)
    lines, cur, cw = [], [], 0
    for i, s in enumerate(toks):
        wl = d.textlength(s, font=f)
        if cur and cw + sp + wl > W - 160:
            lines.append(cur); cur, cw = [], 0
        cur.append(i); cw += (sp if len(cur) > 1 else 0) + wl
    lines.append(cur)
    yy = y
    for ln in lines:
        tot = sum(d.textlength(toks[i], font=f) for i in ln) + sp * (len(ln) - 1)
        x = (W - tot) / 2
        for i in ln:
            on = ws[i][1] <= t
            act = ws[i][1] <= t < (ws[i + 1][1] if i + 1 < len(ws) else g[1] + 0.25)
            col = YEL if act else ((255, 255, 255) if on else (255, 255, 255, 150))
            d.text((x, yy), toks[i], font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
            x += d.textlength(toks[i], font=f) + sp
        yy += 82


def depth(im, t, t0, t1, max_m=85, floors=18, label="KAT"):
    if not (t0 <= t <= t1 + 0.5):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.5))
    u = ease((t - t0 - 0.2) / (t1 - t0 - 0.6))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y0, y1 = 96, 560, 1300
    d.line((x, y0, x, y1), fill=(255, 255, 255, int(110 * a)), width=4)
    nt = floors or 10
    for i in range(nt + 1):
        yy = y0 + (y1 - y0) * i / nt
        ln = 26 if i % 5 == 0 else 14
        d.line((x - ln, yy, x, yy), fill=(255, 255, 255, int(130 * a)), width=3)
    yc = y0 + (y1 - y0) * u
    d.line((x, y0, x, yc), fill=(*YEL, int(255 * a)), width=8)
    d.ellipse((x - 14, yc - 14, x + 14, yc + 14), fill=(*YEL, int(255 * a)))
    f1, f2 = F(SANS, 84), F(SANS, 40)
    d.text((x + 34, yc - 58), f"-{round(max_m * u)} m", font=f1, fill=(255, 255, 255, int(255 * a)),
           stroke_width=5, stroke_fill=(0, 0, 0, int(200 * a)))
    d.text((x + 38, yc + 36), (f"{round(floors * u)}. {label}" if floors else label), font=f2, fill=(*YEL, int(255 * a)),
           stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a)))
    im.alpha_composite(lay)


def counter(im, t, t0, t1, val, label, y=560, pre="", suf=""):
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.25) * (1 - ease((t - t1) / 0.4))
    u = ease((t - t0) / 1.1)
    n = pre + (f"{round(val * u):,}".replace(",", ".") if (val >= 1000 and not (1000 <= val <= 2100 and not suf.strip())) else str(round(val * u))) + suf
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    s = 1 + 0.12 * max(0, 1 - abs((t - t0 - 1.15) / 0.18))
    f = F(SERIF, int(200 * s))
    text_c(d, y, n, f, (255, 255, 255, int(255 * a)), 6, (0, 0, 0, int(170 * a)))
    text_c(d, y + 235, label, F(SANS, 56), (*YEL, int(255 * a)), 4, (0, 0, 0, int(170 * a)))
    im.alpha_composite(lay)


def dots(im, t, t0, t1, n=140, seed=7):
    """Glowing 'secret entrance' dots popping in across the frame."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = 1 - ease((t - t1) / 0.4)
    rng = np.random.default_rng(seed)
    pts = rng.uniform((60, 520), (W - 60, 1330), (n, 2))
    k = int(n * ease((t - t0) / 1.6))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(k):
        x, y = pts[i]
        r = 7 + 3 * math.sin(t * 6 + i)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(*YEL, int(220 * a)))
    lay = Image.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)), lay)
    im.alpha_composite(lay)
    d = ImageDraw.Draw(im)
    lab = f"{round(600 * ease((t - t0) / 1.6))}+ GİZLİ GİRİŞ"
    text_c(d, 400, lab, F(SANS, 78), (255, 255, 255, int(255 * a)), 5, (0, 0, 0))


def route(im, t, t0, t1, pts, legs, wreck):
    """Schematic trade-route map: pts {name:(x,y)}, legs [(a,b,dashed_question)], wreck point name."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((70, 470, W - 70, 1290), 40, fill=(8, 30, 55, int(170 * a)))
    f = F(SANS, 46)
    for i, (p, q, guess) in enumerate(legs):
        k = ease((t - t0 - 0.3 - i * 0.6) / 0.7)
        if k <= 0:
            continue
        (x0, y0), (x1, y1) = pts[p], pts[q]
        L = math.hypot(x1 - x0, y1 - y0)
        n = int(L / 26)
        for j in range(int(n * k)):
            if j % 2:
                continue
            u0, u1 = j / n, (j + 1) / n
            d.line((x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0, x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1),
                   fill=(*(YEL if not guess else (255, 255, 255)), int(255 * a)), width=7)
    for i, (name, (x, y)) in enumerate(pts.items()):
        k = ease((t - t0 - 0.15 * i) / 0.3)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 255, 255, int(255 * a * k)))
        lab = name
        tw = d.textlength(lab, font=f)
        tx = min(max(x - tw / 2, 90), W - 90 - tw)
        d.text((tx, y + 22), lab, font=f, fill=(255, 255, 255, int(255 * a * k)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a * k)))
    kx = ease((t - t0 - 0.3 - len(legs) * 0.6) / 0.35)
    if kx > 0:
        x, y = pts[wreck]
        r = 34 * (1 + 0.5 * (1 - kx))
        col = (255, 70, 60, int(255 * a * kx))
        d.line((x - r, y - r, x + r, y + r), fill=col, width=12)
        d.line((x - r, y + r, x + r, y - r), fill=col, width=12)
        d.text((x + 44, y - 78), "BATTI", font=F(SANS, 56), fill=col, stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a * kx)))
    im.alpha_composite(lay)


CTA_TOP = "YORUMA YAZ"


def badge(im, txt):
    d = ImageDraw.Draw(im)
    f = F(SANS, 40)
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle((40, 78, 40 + tw + 44, 138), 30, fill=YEL)
    d.text((62, 84), txt, font=f, fill=(20, 20, 20))


def mars(im, t, t0, t1):
    """Drawn red planet  ≈  Salda comparison."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.35) * (1 - ease((t - t1) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy, r = 300, 720, 170
    k = ease((t - t0) / 0.6)
    rr = r * (0.6 + 0.4 * k)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(196, 84, 48, int(255 * a)))
    for (dx, dy, cr) in [(-60, -50, 34), (50, 30, 26), (-10, 80, 18), (70, -70, 14)]:
        dx, dy, cr = dx * rr / r, dy * rr / r, cr * rr / r
        d.ellipse((cx + dx - cr, cy + dy - cr, cx + dx + cr, cy + dy + cr), fill=(150, 58, 34, int(255 * a)))
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 160, 120, int(160 * a)), width=4)
    f = F(SANS, 46)
    for txt, x in [("MARS", cx), ("SALDA", W - 300)]:
        tw = d.textlength(txt, font=f)
        d.text((x - tw / 2, cy + r + 30), txt, font=f, fill=(255, 255, 255, int(255 * a)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a)))
    k2 = ease((t - t0 - 0.4) / 0.4)
    sx, sy = W - 300, cy
    d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(64, 200, 210, int(255 * a * k2)))
    d.ellipse((sx - rr * 0.55, sy - rr * 0.35, sx + rr * 0.15, sy + rr * 0.3), fill=(245, 245, 235, int(235 * a * k2)))
    d.ellipse((sx + rr * 0.1, sy + rr * 0.2, sx + rr * 0.6, sy + rr * 0.6), fill=(245, 245, 235, int(235 * a * k2)))
    text_c(d, cy - 60, "≈", F(SERIF, 150), (*YEL, int(255 * a * k2)), 5, (0, 0, 0, int(200 * a * k2)))
    im.alpha_composite(lay)


def curve(im, t, t0, t1, dips=(0.22, 0.45, 0.62, 0.85), label="IŞIK 4 KEZ AZALDI"):
    """Light curve drawn left→right with dips."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    u = min(1, max(0, (t - t0) / max(0.5, (t1 - t0) * 0.8)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, x1, yb = 90, W - 90, 820
    d.rounded_rectangle((60, 560, W - 60, 1000), 36, fill=(5, 10, 30, int(170 * a)))
    d.line((x0, 940, x1, 940), fill=(255, 255, 255, int(90 * a)), width=2)
    pts = []
    n = 300
    for i in range(int(n * u) + 1):
        f = i / n
        y = yb
        for c in dips:
            y += 90 * max(0, 1 - abs(f - c) / 0.018)
        pts.append((x0 + (x1 - x0) * f, y))
    if len(pts) > 1:
        d.line(pts, fill=(*YEL, int(255 * a)), width=7, joint="curve")
        d.ellipse((pts[-1][0] - 10, pts[-1][1] - 10, pts[-1][0] + 10, pts[-1][1] + 10), fill=(255, 255, 255, int(255 * a)))
    seen = sum(1 for c in dips if c <= u)
    text_c(d, 600, f"{label.split()[0]} {seen} KEZ AZALDI" if label.startswith("IŞIK") else label, F(SANS, 54), (255, 255, 255, int(255 * a)), 4, (0, 0, 0, int(180 * a)))
    im.alpha_composite(lay)


def sizes(im, t, t0, t1, items):
    """Circles of relative size: items [(label, rel, (r,g,b))]."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    unit = 26
    total = sum(r * unit * 2 for _, r, _ in items) + 40 * (len(items) - 1)
    x = (W - total) / 2
    cy = 900
    f = F(SANS, 42)
    for i, (lab, r, col) in enumerate(items):
        k = ease((t - t0 - 0.25 * i) / 0.4)
        rr = r * unit * k
        cx = x + r * unit
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(*col, int(255 * a * k)))
        tw = d.textlength(lab, font=f)
        d.text((cx - tw / 2, cy + r * unit + 20), lab, font=f, fill=(255, 255, 255, int(255 * a * k)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a * k)))
        x += r * unit * 2 + 40
    im.alpha_composite(lay)


def thermo(im, t, t0, t1, val=36, label="YAZ KIŞ"):
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    u = ease((t - t0 - 0.2) / 1.2)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y0, y1 = 170, 560, 1180
    d.rounded_rectangle((x - 34, y0, x + 34, y1), 34, fill=(255, 255, 255, int(200 * a)))
    d.ellipse((x - 62, y1 - 40, x + 62, y1 + 84), fill=(255, 255, 255, int(200 * a)))
    d.ellipse((x - 48, y1 - 26, x + 48, y1 + 70), fill=(255, 90, 60, int(255 * a)))
    top = y1 - (y1 - y0 - 50) * u * 0.9
    d.rounded_rectangle((x - 20, top, x + 20, y1 + 10), 20, fill=(255, 90, 60, int(255 * a)))
    f = F(SERIF, 190)
    d.text((x + 110, 640), f"{round(val * u)}°C", font=f, fill=(255, 255, 255, int(255 * a)), stroke_width=6, stroke_fill=(0, 0, 0, int(170 * a)))
    d.text((x + 120, 870), label, font=F(SANS, 64), fill=(*YEL, int(255 * a)), stroke_width=4, stroke_fill=(0, 0, 0, int(170 * a)))
    im.alpha_composite(lay)


def columns(im, t, t0, t1, label="MS 692"):
    """Three columns topple, then water rises."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    base = 1180
    d.rounded_rectangle((60, 520, W - 60, base + 60), 36, fill=(10, 16, 40, int(150 * a)))
    shake = 8 * math.sin(t * 60) * max(0, 1 - abs(t - t0 - 0.9) / 0.4)
    for i, cx in enumerate((250, 560, 830)):
        k = ease((t - t0 - 0.8 - 0.15 * i) / 0.6)
        ang = (80 if i == 0 else -80) * k * math.pi / 180
        hgt, wd = 380, 66
        pts = [(-wd / 2, 0), (wd / 2, 0), (wd / 2, -hgt), (-wd / 2, -hgt)]
        rot = [(cx + shake + px * math.cos(ang) - py * math.sin(ang), base + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
        d.polygon(rot, fill=(235, 228, 210, int(255 * a)))
        for j in (-0.25, 0, 0.25):
            px0, py0, px1, py1 = j * wd, -10, j * wd, -hgt + 10
            d.line((cx + shake + px0 * math.cos(ang) - py0 * math.sin(ang), base + px0 * math.sin(ang) + py0 * math.cos(ang),
                    cx + shake + px1 * math.cos(ang) - py1 * math.sin(ang), base + px1 * math.sin(ang) + py1 * math.cos(ang)),
                   fill=(190, 180, 160, int(255 * a)), width=4)
    kw = ease((t - t0 - 1.9) / 1.0)
    if kw > 0:
        wl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(wl).rectangle((60, base + 60 - 300 * kw, W - 60, base + 60), fill=(80, 200, 220, int(110 * a)))
        lay.alpha_composite(wl)
        d = ImageDraw.Draw(lay)
    text_c(d, 560, label, F(SERIF, 120), (255, 255, 255, int(255 * a)), 5, (0, 0, 0, int(170 * a)))
    k3 = ease((t - t0 - 2.2) / 0.4)
    text_c(d, 700, "DEPREM → TERMAL SU → HAVUZ", F(SANS, 46), (*YEL, int(255 * a * k3)), 4, (0, 0, 0, int(170 * a * k3)))
    im.alpha_composite(lay)


def bars(im, t, t0, t1, items, title="PUAN DURUMU"):
    """Horizontal bars: items [(label, value, highlight)]."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    n = len(items)
    top = 600
    d.rounded_rectangle((60, top - 110, W - 60, top + n * 150 + 20), 36, fill=(10, 16, 40, int(180 * a)))
    text_c(d, top - 90, title, F(SANS, 50), (*YEL, int(255 * a)))
    vmax = max(v for _, v, _ in items)
    fl, fv = F(SANS, 50), F(SERIF, 70)
    for i, (lab, v, hi) in enumerate(items):
        k = ease((t - t0 - 0.2 - 0.2 * i) / 0.8)
        y = top + i * 150
        d.text((100, y), lab, font=fl, fill=(255, 255, 255, int(255 * a)))
        L = (W - 340) * (v / vmax) * k
        col = YEL if hi else (255, 255, 255)
        d.rounded_rectangle((100, y + 66, 100 + max(L, 20), y + 116), 25, fill=(*col, int(230 * a)))
        d.text((120 + L, y + 50), str(round(v * k)), font=fv, fill=(*col, int(255 * a)), stroke_width=4, stroke_fill=(0, 0, 0, int(180 * a)))
    im.alpha_composite(lay)


def mound(im, t, t0, t1, h_label="≈50 m", w_label="≈150 m çap"):
    """Tumulus cross-section with a hidden '?' chamber."""
    if not (t0 <= t <= t1 + 0.4):
        return
    a = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.4))
    k = ease((t - t0) / 0.9)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((60, 520, W - 60, 1250), 36, fill=(10, 16, 40, int(170 * a)))
    base, cx = 1150, W // 2
    hh = 420 * k
    d.polygon([(130, base), (W - 130, base), (cx + 60, base - hh), (cx - 60, base - hh)], fill=(170, 150, 120, int(235 * a)))
    for i in range(1, 6):
        y = base - hh * i / 6
        d.line((130 + (cx - 190) * i / 6, y, W - 130 - (cx - 190) * i / 6, y), fill=(140, 120, 95, int(200 * a)), width=3)
    kq = ease((t - t0 - 0.9) / 0.4)
    if kq > 0:
        r = 46 + 6 * math.sin(t * 8)
        d.ellipse((cx - r, base - 120 - r, cx + r, base - 120 + r), fill=(20, 20, 20, int(230 * a * kq)), outline=(*YEL, int(255 * a * kq)), width=5)
        tw = d.textlength("?", font=F(SERIF, 80))
        d.text((cx - tw / 2, base - 170), "?", font=F(SERIF, 80), fill=(*YEL, int(255 * a * kq)))
    kl = ease((t - t0 - 0.6) / 0.4)
    f = F(SANS, 46)
    d.line((W - 110, base, W - 110, base - hh), fill=(255, 255, 255, int(220 * a * kl)), width=4)
    d.text((W - 330, base - hh / 2 - 30), h_label, font=f, fill=(255, 255, 255, int(255 * a * kl)), stroke_width=4, stroke_fill=(0, 0, 0, int(180 * a * kl)))
    text_c(d, base + 20, w_label, f, (255, 255, 255, int(255 * a * kl)), 4, (0, 0, 0, int(180 * a * kl)))
    text_c(d, 560, "MEZAR ODASI?", F(SERIF, 90), (*YEL, int(255 * a * kq)), 5, (0, 0, 0, int(180 * a * kq)))
    im.alpha_composite(lay)


def nextcard(im, t, t0, title, sub, top="YARIN"):
    if t < t0:
        return
    k = ease((t - t0) / 0.35)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle((60, 520, W - 60, 1260), 40, fill=(10, 16, 40, int(170 * k)))
    d = ImageDraw.Draw(lay)
    text_c(d, 560 - (1 - k) * 40, top, F(SANS, 64), (*YEL, int(255 * k)))
    text_c(d, 650 - (1 - k) * 40, title, F(SERIF, 150), (255, 255, 255, int(255 * k)), 4, (0, 0, 0, int(160 * k)))
    fs = F(SANS, 56)
    words, lines, cur = sub.split(), [], ""
    for w in words:
        if d.textlength((cur + " " + w).strip(), font=fs) > W - 180:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    k2 = ease((t - t0 - 0.3) / 0.4)
    for i, ln in enumerate(lines):
        text_c(d, 860 + i * 74, ln, fs, (255, 255, 255, int(235 * k2)))
    k3 = ease((t - t0 - 0.8) / 0.4)
    text_c(d, 860 + len(lines) * 74 + 50, "TAKİPTE KAL 🔔".replace(" 🔔", ""), F(SANS, 60), (*YEL, int(255 * k3)), 4, (0, 0, 0, int(160 * k3)))
    im.alpha_composite(lay)


def cta(im, t, t0, a_txt, b_txt, t1=999):
    if t < t0 or t > t1:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = F(SANS, 70)
    for i, (s, bg, fg) in enumerate([(a_txt, YEL, (20, 20, 20)), (b_txt, (255, 255, 255), (20, 20, 20))]):
        k = ease((t - t0 - i * 0.18) / 0.35)
        if k <= 0:
            continue
        tw = d.textlength(s, font=f)
        cx = W / 2 + (-230 if i == 0 else 230)
        yy = 760 + (1 - k) * 80
        d.rounded_rectangle((cx - tw / 2 - 44, yy, cx + tw / 2 + 44, yy + 120), 60, fill=(*bg, int(255 * k)))
        d.text((cx - tw / 2, yy + 18), s, font=f, fill=(*fg, int(255 * k)))
    k = ease((t - t0) / 0.3)
    text_c(d, 640, CTA_TOP, F(SANS, 52), (255, 255, 255, int(255 * k)), 4, (0, 0, 0, int(170 * k)))
    im.alpha_composite(lay)


def main(spec_path, audio, out):
    sp = json.load(open(spec_path))
    words = sp["words"]
    dur = sp["dur"]
    logo = Image.open(sp["logo"]).convert("RGBA")
    logo.thumbnail((150, 150))
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", audio, "-filter_complex", sp.get("afilter", "[1:a]loudnorm=I=-14:TP=-1.5[a]"),
         "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    scenes = sp["scenes"]
    si, clip = -1, None
    N = int(dur * FPS)
    for fi in range(N):
        t = fi / FPS
        j = max(i for i, s in enumerate(scenes) if s["t"] <= t)
        if j != si:
            if clip:
                clip.close()
            s = scenes[j]
            clip = Clip(s["src"], s.get("ss", 0.3), tuple(s.get("zoom", (1.0, 1.12))), tuple(s.get("pan", (0, 0))), s.get("loop", True))
            si = j
            prev_end = None
        s = scenes[j]
        t_end = scenes[j + 1]["t"] if j + 1 < len(scenes) else dur
        u = (t - s["t"]) / (t_end - s["t"])
        im = clip.frame(u).convert("RGBA")
        if s.get("dark"):
            im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), s["dark"])
        im.alpha_composite(SH)
        # cut flash
        dt = t - s["t"]
        if j > 0 and dt < 0.1:
            im = Image.blend(im, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.35 * (1 - dt / 0.1))
        for o in sp["overlays"]:
            k = o["k"]
            if k == "hook":
                hook(im, t, o["lines"], o["place"], o["out"])
            elif k == "depth":
                depth(im, t, o["t0"], o["t1"], o.get("max_m", 85), o.get("floors", 18), o.get("label", "KAT"))
            elif k == "counter":
                counter(im, t, o["t0"], o["t1"], o["val"], o["label"], o.get("y", 560), o.get("pre", ""), o.get("suf", ""))
            elif k == "route":
                route(im, t, o["t0"], o["t1"], {kk: tuple(v) for kk, v in o["pts"].items()}, o["legs"], o["wreck"])
            elif k == "dots":
                dots(im, t, o["t0"], o["t1"])
            elif k == "mars":
                mars(im, t, o["t0"], o["t1"])
            elif k == "curve":
                curve(im, t, o["t0"], o["t1"])
            elif k == "sizes":
                sizes(im, t, o["t0"], o["t1"], [(a, b, tuple(c)) for a, b, c in o["items"]])
            elif k == "thermo":
                thermo(im, t, o["t0"], o["t1"], o.get("val", 36), o.get("label", "YAZ KIŞ"))
            elif k == "columns":
                columns(im, t, o["t0"], o["t1"], o.get("label", "MS 692"))
            elif k == "bars":
                bars(im, t, o["t0"], o["t1"], [tuple(x) for x in o["items"]], o.get("title", "PUAN DURUMU"))
            elif k == "mound":
                mound(im, t, o["t0"], o["t1"])
            elif k == "next":
                nextcard(im, t, o["t0"], o["title"], o["sub"], o.get("top", "YARIN"))
            elif k == "cta":
                cta(im, t, o["t0"], o["a"], o["b"], o.get("t1", 999))
        karaoke(im, t, words, sp["groups"])
        if sp.get("note"):
            dn = ImageDraw.Draw(im)
            fn = F(SANS, 30)
            tw = dn.textlength(sp["note"], font=fn)
            dn.text(((W - tw) / 2, 1860), sp["note"], font=fn, fill=(255, 255, 255, 170))
        if sp.get("badge"):
            badge(im, sp["badge"])
        im.alpha_composite(logo, (W - logo.width - 40, 70))
        enc.stdin.write(im.convert("RGB").tobytes())
    clip.close()
    enc.stdin.close()
    enc.wait()


if __name__ == "__main__":
    main(*sys.argv[1:4])
