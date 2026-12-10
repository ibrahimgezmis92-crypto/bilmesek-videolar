"""Isometric 'animated explainer' template (A/B variant D).
usage: python3 anim.py spec.json audio.wav out.mp4 [--preview DIR] [--assets DIR]
spec: {"beats":[{"say":..., "label":"KAR TATİLİ!", "act":"snow|stamp|books|phone|weather|snowman|cta", "hud":["KAR", 0, 35, " cm"]}]}
"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bdo import timing  # word/beat timing from audio

W, H, FPS = 1080, 1920, 30
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def F(s): return ImageFont.truetype(FB, s)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x, s=1.7): x = max(0, min(1, x)); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2

# ---------------------------------------------------------------- iso helpers
S = 41; CX, CY = W // 2, 1090
C30 = math.cos(math.radians(30))
def P(x, y, z=0): return (CX + (x - y) * S * C30, CY + (x + y) * S * 0.5 - z * S)
def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c[:3])
def box(d, x, y, z, w, l, h, c, top=None):
    p = lambda a, b, cc: P(a, b, cc)
    d.polygon([p(x, y + l, z), p(x + w, y + l, z), p(x + w, y + l, z + h), p(x, y + l, z + h)], fill=shade(c, .78))   # front-left
    d.polygon([p(x + w, y, z), p(x + w, y + l, z), p(x + w, y + l, z + h), p(x + w, y, z + h)], fill=shade(c, .62))   # front-right
    d.polygon([p(x, y, z + h), p(x + w, y, z + h), p(x + w, y + l, z + h), p(x, y + l, z + h)], fill=top or c)
def windows(d, x, y, z, w, l, h, rows, cols, col=(150, 205, 235)):
    for r in range(rows):
        zz = z + 0.6 + r * (h - 0.8) / rows
        for k in range(cols):
            xx = x + 0.35 + k * (w - 0.5) / cols
            d.polygon([P(xx, y + l, zz), P(xx + 0.45, y + l, zz), P(xx + 0.45, y + l, zz + 0.55), P(xx, y + l, zz + 0.55)], fill=col)
            yy = y + 0.35 + k * (l - 0.5) / cols
            d.polygon([P(x + w, yy, zz), P(x + w, yy + 0.45, zz), P(x + w, yy + 0.45, zz + 0.55), P(x + w, yy, zz + 0.55)], fill=shade(col, .85))
def roof(d, x, y, z, w, l, h, c):
    a, b = P(x, y + l / 2, z + h), P(x + w, y + l / 2, z + h)
    d.polygon([P(x, y + l, z), P(x + w, y + l, z), b, a], fill=c)
    d.polygon([P(x + w, y, z), P(x + w, y + l, z), b], fill=shade(c, .7))
def tree(d, x, y, s=1.0):
    box(d, x - .12, y - .12, 0, .24, .24, .6 * s, (110, 75, 45))
    for i, (r, zz) in enumerate([(1.0, .5), (.75, 1.25), (.5, 1.9)]):
        r *= s; cx, cy = P(x, y, zz * s)
        top = P(x, y, (zz + .9) * s)
        d.polygon([(cx - r * S, cy), (cx + r * S, cy), top], fill=(45, 120, 70))
        d.polygon([(top[0] - r * S * .35, top[1] + r * S * .5), (top[0] + r * S * .35, top[1] + r * S * .5), top], fill=(245, 250, 255))

def base_scene():
    im = Image.new("RGB", (W, H)); a = np.linspace(0, 1, H)[:, None]
    sky = (np.array([120, 160, 205]) * (1 - a) + np.array([200, 220, 240]) * a)
    im = Image.fromarray(np.repeat(sky[:, None, :], W, 1).reshape(H, W, 3).astype(np.uint8))
    d = ImageDraw.Draw(im)
    g = [P(-11, -11), P(11, -11), P(11, 11), P(-11, 11)]
    d.polygon(g, fill=(228, 237, 247))
    for k in range(-11, 12, 2): d.line([P(k, -11), P(k, 11)], fill=(214, 226, 240), width=2); d.line([P(-11, k), P(11, k)], fill=(214, 226, 240), width=2)
    d.polygon([P(-11, 2), P(11, 2), P(11, 5), P(-11, 5)], fill=(120, 128, 142))           # road
    for k in range(-10, 11, 3): d.polygon([P(k, 3.4), P(k + 1.4, 3.4), P(k + 1.4, 3.6), P(k, 3.6)], fill=(245, 245, 245))
    # back buildings
    for (x, y, w, l, h, c, rc) in [(-10, -9, 3, 3, 6, (235, 215, 185), (190, 60, 50)), (-5, -10, 3, 3, 8, (225, 200, 170), (180, 55, 45)),
                                   (-1, -11, 3, 3, 5, (240, 225, 200), (195, 65, 55)), (4, -10, 3, 3, 7, (230, 210, 180), (185, 60, 50)), (8, -7, 2.5, 3, 5, (215, 205, 190), (170, 60, 50))]:
        box(d, x, y, 0, w, l, h, c); windows(d, x, y, 0, w, l, h, int(h // 1.4), 3); roof(d, x, y, h, w, l, 1.2, rc)
        d.polygon([P(x, y, h), P(x + w, y, h), P(x + w, y + l, h), P(x, y + l, h)], fill=(245, 250, 255))
    # school
    box(d, -4, -4, 0, 7, 4, 3.2, (220, 120, 90)); windows(d, -4, -4, 0, 7, 4, 3.2, 2, 6, (170, 215, 240))
    roof(d, -4, -4, 3.2, 7, 4, 1.4, (120, 70, 60))
    sx, sy = P(-.5, 0, 2.6); d.rounded_rectangle([sx - 120, sy - 30, sx + 120, sy + 22], 8, fill=(255, 255, 255)); d.text((sx, sy - 4), "OKUL", font=F(34), fill=(40, 40, 60), anchor="mm")
    box(d, 3.6, -1.2, 0, .12, .12, 4.4, (200, 200, 205))
    fx, fy = P(3.66, -1.14, 4.4); d.rectangle([fx, fy, fx + 70, fy + 44], fill=(215, 30, 40))
    d.ellipse([fx + 20, fy + 10, fx + 44, fy + 34], fill=(255, 255, 255)); d.ellipse([fx + 26, fy + 12, fx + 48, fy + 32], fill=(215, 30, 40))
    sc_, sy_ = fx + 52, fy + 22; pts = [(sc_ + 9 * math.cos(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else .42), sy_ + 9 * math.sin(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else .42)) for k in range(10)]; d.polygon(pts, fill=(255, 255, 255))
    for (x, y, s) in [(-7, 0, 1), (6, -3, 1.1), (8, 7, .9), (-8, 7, 1.2), (5, 9, .8), (-5, 9.5, .9)]: tree(d, x, y, s)
    return im

class Snow:
    def __init__(s, n=220):
        r = random.Random(4); s.p = [(r.random() * W, r.random() * H, 2 + r.random() * 5, 40 + r.random() * 90, r.random() * 6) for _ in range(n)]
    def draw(s, d, t, k=1.0):
        for i, (x, y, rr, v, ph) in enumerate(s.p):
            if i > len(s.p) * k: break
            yy = (y + t * v * 2) % H; xx = (x + math.sin(t * 1.3 + ph) * 25) % W
            d.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=(255, 255, 255, 220))

def label3d(im, text, cx, cy, size, p, col=(255, 196, 40), t=0):
    if p <= 0: return
    while F(size).getlength(text) > W - 90: size -= 4
    f = F(size); sc = back(p)
    L = Image.new("RGBA", (W, size * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(L); y0 = size * 1.2
    for k in range(12, 0, -1): d.text((W / 2 + k * .8, y0 + k * 1.4), text, font=f, fill=shade(col, .45) + (255,), anchor="mm")
    d.text((W / 2, y0), text, font=f, fill=col + (255,), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255))
    if sc != 1: L = L.resize((max(1, int(W * sc)), max(1, int(size * 3 * sc))), Image.BICUBIC)
    bob = math.sin(t * 2.2) * 8
    im.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2 + bob)))

def hud(im, title, val, p):
    if p <= 0: return
    d = ImageDraw.Draw(im); x, y = 40, 190; a = int(235 * ease(p * 3))
    d.rounded_rectangle([x, y, x + 330, y + 120], 18, fill=(20, 28, 40, a))
    d.text((x + 24, y + 16), title, font=F(28), fill=(170, 190, 215, a))
    d.text((x + 24, y + 50), val, font=F(50), fill=(255, 255, 255, a))

def caption(im, word, p):
    if not word: return
    d = ImageDraw.Draw(im); f = F(int(84 * (0.85 + 0.15 * ease(p * 4))))
    d.text((W / 2, 1560), word, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(15, 20, 30))

def phone(im, p, t):
    if p <= 0: return
    q = back(p); w, h = int(380 * q), int(700 * q)
    if w < 10: return
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(50 * q), fill=(25, 25, 30))
    m = int(18 * q); d.rounded_rectangle([m, m, w - m, h - m], int(36 * q), fill=(130, 175, 220))
    # child silhouette + snow
    cx, cy = w // 2, int(h * .58)
    d.ellipse([cx - 60 * q, cy - 170 * q, cx + 60 * q, cy - 50 * q], fill=(255, 214, 170))
    d.pieslice([cx - 70 * q, cy - 185 * q, cx + 70 * q, cy - 75 * q], 180, 360, fill=(215, 40, 50))
    d.rounded_rectangle([cx - 95 * q, cy - 45 * q, cx + 95 * q, cy + 170 * q], int(50 * q), fill=(40, 90, 180))
    d.ellipse([cx - 25 * q, cy - 130 * q, cx - 12 * q, cy - 117 * q], fill=(30, 30, 30)); d.ellipse([cx + 12 * q, cy - 130 * q, cx + 25 * q, cy - 117 * q], fill=(30, 30, 30))
    d.arc([cx - 25 * q, cy - 115 * q, cx + 25 * q, cy - 80 * q], 20, 160, fill=(30, 30, 30), width=max(1, int(5 * q)))
    rec = int(t * 2) % 2 == 0
    d.ellipse([w - 90 * q, 50 * q, w - 60 * q, 80 * q], fill=(230, 30, 40) if rec else (120, 20, 25))
    d.text((w - 105 * q, 65 * q), "REC", font=F(max(8, int(26 * q))), fill=(255, 255, 255), anchor="rm")
    im.alpha_composite(L.rotate(math.sin(t * 2) * 3, expand=True, resample=Image.BICUBIC), (int(W / 2 - w / 2 + 170), int(620 - h / 2 + 300)))

def books(d, p):
    cols = [(220, 60, 60), (60, 120, 200), (240, 180, 40), (70, 160, 90), (150, 80, 170), (230, 120, 50), (60, 170, 180), (200, 70, 120)]
    n = int(p * 8 + .999)
    for i in range(n):
        f = ease((p * 8 - i)); z = .47 * i + (1 - f) * 4
        box(d, .6 + (i % 2) * .1, 6.2, z, 2.6, 1.8, .45, cols[i % len(cols)], top=(250, 245, 230))

def snowman(d, p, t):
    parts = [(0, 0.0, 1.6), (1, 2.3, 1.15), (2, 3.9, .8)]
    for i, zz, r in parts:
        f = ease(p * 3 - i)
        if f <= 0: continue
        zz += (1 - f) * 4
        cx, cy = P(-3.2, 6.8, zz + r); R = r * S * 1.05
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(252, 253, 255), outline=(200, 212, 228), width=3)
        if i == 2:
            d.ellipse([cx - 14, cy - 10, cx - 4, cy], fill=(30, 30, 30)); d.ellipse([cx + 4, cy - 10, cx + 14, cy], fill=(30, 30, 30))
            d.polygon([(cx, cy + 2), (cx + 40, cy + 8), (cx, cy + 12)], fill=(240, 130, 30))
            d.rectangle([cx - 26, cy - R - 30, cx + 26, cy - R + 2], fill=(30, 30, 35)); d.rectangle([cx - 40, cy - R, cx + 40, cy - R + 8], fill=(30, 30, 35))
        if i == 1: d.rectangle([cx - R, cy - R * .55, cx + R, cy - R * .3], fill=(215, 40, 50))

def weather(d, p, t):
    if p <= 0: return
    for k, (x, y) in enumerate([(280, 760), (540, 700), (800, 760)]):
        f = back(p * 2 - k * .3)
        if f <= 0: continue
        y += math.sin(t * 2 + k) * 10; r = 70 * f
        d.ellipse([x - r, y - r * .7, x + r, y + r * .5], fill=(255, 255, 255, 240)); d.ellipse([x - r * .6, y - r * 1.1, x + r * .4, y], fill=(255, 255, 255, 240))
        for j in range(3):
            fx = x - 40 * f + j * 40 * f; fy = y + 60 * f + ((t * 60 + j * 20) % 50)
            d.text((fx, fy), "❄" if False else "*", font=F(int(40 * f) + 1), fill=(120, 170, 230, 255), anchor="mm")

def stamp(im, text, p):
    if p <= 0: return
    q = back(p, 2.4); f = F(int(110 * q) + 1)
    L = Image.new("RGBA", (700, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([20, 30, 680, 230], 26, outline=(225, 35, 45, 235), width=14)
    d.text((350, 130), text, font=F(118), fill=(225, 35, 45, 235), anchor="mm")
    L = L.rotate(-12, expand=True, resample=Image.BICUBIC)
    s = 1.6 - .6 * ease(p * 2); L = L.resize((int(L.width * s), int(L.height * s)))
    im.alpha_composite(L, (int(W / 2 - L.width / 2), int(1030 - L.height / 2)))


def hexagon(d, cx, cy, r, col, w=0):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    d.polygon(pts, fill=col, outline=(120, 170, 220), width=3)
    for k in range(6):
        a = math.radians(60 * k + 30); d.line([(cx, cy), (cx + r * .8 * math.cos(a), cy + r * .8 * math.sin(a))], fill=(170, 205, 240), width=3)

def bridges(im, p, t, broken=0.0):
    if p <= 0: return
    q = back(p); R = int(280 * q)
    if R < 10: return
    L = Image.new("RGBA", (2 * R + 40, 2 * R + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = R + 20
    d.ellipse([20, 20, 2 * R + 20, 2 * R + 20], fill=(235, 245, 255, 250), outline=(40, 90, 160), width=12)
    pts = [(0, 0), (-.55, -.35), (.55, -.35), (-.55, .38), (.55, .38), (0, -.72), (0, .74)]
    P2 = [(c + x * R, c + y * R) for x, y in pts]
    rr = .2 * R
    for i in range(len(P2)):
        for j in range(i + 1, len(P2)):
            (x1, y1), (x2, y2) = P2[i], P2[j]
            if math.hypot(x1 - x2, y1 - y2) > .72 * R: continue
            if broken > 0:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2; g = 10 * broken
                d.line([(x1, y1), (mx - g, my - g)], fill=(120, 190, 255), width=int(14 * q)); d.line([(mx + g, my + g), (x2, y2)], fill=(120, 190, 255), width=int(14 * q))
                d.line([(mx - 14, my + 10), (mx, my - 4), (mx + 12, my + 12)], fill=(230, 40, 50), width=5)
            else:
                d.line([(x1, y1), (x2, y2)], fill=(90, 160, 240), width=int(14 * q))
    for (x, y) in P2: hexagon(d, x, y, rr, (250, 252, 255))
    sh = (math.sin(t * 60) * 6 * broken) if broken else 0
    im.alpha_composite(L, (int(W / 2 - L.width / 2 + sh), int(930 - L.height / 2)))

def flash(im, p):
    if 0 < p < .15: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230 * (1 - p / .15)))))

def main():
    spec = json.load(open(sys.argv[1])); audio, out = sys.argv[2], sys.argv[3]
    assets = sys.argv[sys.argv.index("--assets") + 1] if "--assets" in sys.argv else "assets"
    prev = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    beats = spec["beats"]; T = timing(audio, beats)
    starts = [0.0] + T["starts"][1:]; ends = starts[1:] + [T["end"]]
    words = [(tt, w) for j, b in enumerate(beats) for tt, w in zip(T["words"][j], b["say"].split())]
    base = base_scene(); snow = Snow()
    logo = Image.open(f"{assets}/logo-genz.png").convert("RGBA"); logo = logo.resize((200, int(200 * logo.height / logo.width)))
    pile = [0.0]
    def frame(t):
        bi = max(i for i in range(len(starts)) if starts[i] <= t + 1e-6); b = beats[bi]; tb = t - starts[bi]
        z = 1.0 + 0.06 * t / T["end"]; zx = 0.25 * math.sin(t * .2)
        bw, bh = int(W / z), int(H / z); ox = int((W - bw) / 2 + zx * 40); oy = int((H - bh) / 2)
        im = base.crop((ox, oy, ox + bw, oy + bh)).resize((W, H), Image.BILINEAR).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        # accumulated snow layer on ground (grows over whole video)
        a = int(120 * min(1, t / 8)); d.polygon([P(-11, -11), P(11, -11), P(11, 11), P(-11, 11)], fill=(255, 255, 255, a // 3))
        acts = [x["act"] for x in beats[:bi + 1]]
        if "books" in acts:
            j = acts.index("books"); books(d, min(1, (t - starts[j]) / 2.0))
        if "snowman" in acts:
            j = acts.index("snowman"); snowman(d, min(1, (t - starts[j]) / 1.8), t)
        snow.draw(d, t, 1.0 if bi < 2 else .55)
        if b["act"] == "weather": weather(d, min(1, tb / .6), t)
        im = im.convert("RGBA")
        if b["act"] == "phone": phone(im, min(1, tb / .5), t)
        if b["act"] == "bridges": bridges(im, min(1, tb / .5), t)
        if b["act"] == "crack": bridges(im, 1, t, broken=min(1, tb / .4))
        if b["act"] == "stamp" or (b["act"] == "crack" and b.get("stamp")): stamp(im, b.get("stamp", "TATİL"), min(1, (tb - .3) / .5))
        if b["act"] == "snowman": flash(im, tb - 1.9)
        if b.get("hud"):
            ttl, v0, v1, suf = b["hud"]; v = v0 + (v1 - v0) * ease(tb / 2.2); hud(im, ttl, f"{int(round(v))}{suf}", tb / .4)
        label3d(im, b["label"], W / 2, 470, b.get("lsize", 96), min(1, tb / .45), tuple(b.get("lcol", (255, 196, 40))), t)
        if bi == 0 and t < T["intro"] + .2:
            q = 1 - ease((t - T["intro"] + .3) / .5) if t > T["intro"] - .3 else 1
            L = Image.open(f"{assets}/logo-genz.png").convert("RGBA"); s = int(620 * back(min(1, t / .4)))
            if s > 10:
                L = L.resize((s, int(s * L.height / L.width))); L.putalpha(L.getchannel("A").point(lambda v: int(v * q)))
                im.alpha_composite(L, (int(W / 2 - L.width / 2), int(960 - L.height / 2)))
        else:
            im.alpha_composite(logo, (W - 240, 200))
        cw = [w for tt, w in words if tt <= t + .02]; wt = [tt for tt, w in words if tt <= t + .02]
        if cw and t < T["end"] - .9 and (t > T["intro"]): caption(im, cw[-1].strip(",.!?…:").replace("i", "İ").replace("ı", "I").upper(), t - wt[-1])
        return im.convert("RGB")
    if prev:
        os.makedirs(prev, exist_ok=True)
        for bi in range(len(starts)): frame(min(ends[bi] - .3, starts[bi] + 1.6)).save(f"{prev}/p{bi}.jpg", quality=88)
        frame(.6).save(f"{prev}/intro.jpg", quality=88); print(json.dumps({k: T[k] for k in ("starts", "end")})); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", audio, "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5,apad,aformat=sample_rates=48000:channel_layouts=stereo[a]",
                          "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "23", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(T["end"] * FPS)): p.stdin.write(frame(fi / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(out + ".part.mp4", out)

if __name__ == "__main__": main()
