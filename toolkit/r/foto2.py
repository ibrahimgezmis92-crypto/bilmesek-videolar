"""Bilmesek De Olur — FOTO template: real photos / short clips with Ken Burns, captions synced to the voice.
usage: python3 foto.py spec.json audio out.mp4 [--preview DIR] [--assets DIR] [--media DIR]"""
import json, math, os, subprocess, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bdo import W, H, FPS, F, SANS, ease, back, fitfont, wrap, paste_alpha, text_layer, timing, Brand, emoji

R_GRAD = None
NBG, YEL, WHT, MUT = (12, 20, 36), (255, 201, 51), (245, 247, 250), (160, 175, 200)
CX0, CY0, CW, CH = 70, 350, 940, 740          # media card
def cover(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((max(w, int(im.width * s + .5)), max(h, int(im.height * s + .5))), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))

class Foto:
    header = (W / 2, 215, 230)
    def __init__(self, spec, T, media):
        self.spec, self.T, self.media = spec, T, media
        self.src, self.bg, self.vid = {}, {}, {}
        for b in spec["beats"]:
            for key in ("img", "vid"):
                n = b.get(key)
                if not n or n in self.src or n in self.vid: continue
                if key == "img":
                    im = Image.open(os.path.join(media, n)).convert("RGB")
                    self.src[n] = cover(im, int(CW * 1.25), int(CH * 1.25))
                    bg = cover(im, W // 4, H // 4).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
                    self.bg[n] = Image.blend(Image.new("RGB", (W, H), NBG), bg, 0.42).convert("RGBA")
                else:
                    fr = sorted(glob.glob(os.path.join(media, n, "*.jpg")))
                    self.vid[n] = fr
                    im = Image.open(fr[0]).convert("RGB")
                    bg = cover(im, W // 4, H // 4).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
                    self.bg[n] = Image.blend(Image.new("RGB", (W, H), NBG), bg, 0.42).convert("RGBA")
        self.plain = Image.new("RGBA", (W, H), NBG + (255,)); d = ImageDraw.Draw(self.plain)
        for i in range(-H, W + H, 160): d.polygon([(i, 0), (i + 60, 0), (i + 60 - H * 0.35, H), (i - H * 0.35, H)], fill=(22, 34, 58))
        m = Image.new("L", (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=255); self.mask = m
        sh = Image.new("RGBA", (CW + 120, CH + 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([60, 70, CW + 60, CH + 70], 44, fill=(0, 0, 0, 150))
        self.shadow = sh.filter(ImageFilter.GaussianBlur(24))
    def card(self, b, tb, bd, bi):
        n = b.get("img") or b.get("vid")
        if b.get("vid"):
            fr = self.vid[n]; k = min(len(fr) - 1, int(tb * FPS)); im = cover(Image.open(fr[k]).convert("RGB"), CW, CH)
        else:
            src = self.src[n]; p = min(1, tb / max(bd, 1)); z = 1.0 + 0.16 * p if bi % 2 == 0 else 1.16 - 0.16 * p
            cw, ch = src.width / z / 1.25 * 1.0, src.height / z / 1.25
            dx = (src.width - cw) * (0.5 + (0.25 if bi % 3 == 1 else -0.25 if bi % 3 == 2 else 0) * (p - 0.5))
            dy = (src.height - ch) / 2
            im = src.crop((int(dx), int(dy), int(dx + cw), int(dy + ch))).resize((CW, CH), Image.BILINEAR)
        out = im.convert("RGBA"); out.putalpha(self.mask); return out
    def frame(self, t, bi, tb, bd):
        b = self.spec["beats"][bi]; n = b.get("img") or b.get("vid")
        bk = n
        if not bk:
            for j in range(bi, -1, -1):
                bj = self.spec["beats"][j]; bk = bj.get("img") or bj.get("vid")
                if bk: break
            if not bk:
                for bj in self.spec["beats"]:
                    bk = bj.get("img") or bj.get("vid")
                    if bk: break
        im = (self.bg[bk] if bk else self.plain).copy(); d = ImageDraw.Draw(im)
        d.rectangle([80, 120, W - 80, 128], fill=(255, 255, 255, 60)); d.rectangle([80, 120, 80 + (W - 160) * min(1, t / self.T["end"]), 128], fill=YEL)
        im.alpha_composite(R_GRAD)
        cap = b.get("cap", []); last = bi == len(self.spec["beats"]) - 1
        if n:
            p = ease(tb / 0.35); sc = 0.9 + 0.1 * back(min(1, tb / 0.4), 1.4)
            C = self.card(b, tb, bd, bi)
            S = self.shadow
            if sc != 1: C = C.resize((int(CW * sc), int(CH * sc)), Image.BILINEAR); S = S.resize((int(S.width * sc), int(S.height * sc)), Image.BILINEAR)
            cx, cy = W / 2, CY0 + CH / 2 + (1 - p) * 60
            paste_alpha(im, S, (cx - S.width / 2, cy - S.height / 2 + 10), p)
            paste_alpha(im, C, (cx - C.width / 2, cy - C.height / 2), p)
            if b.get("credit"):
                f = F(SANS, 24); L = text_layer("Görsel: " + b["credit"], f, (220, 225, 235)); L2 = Image.new("RGBA", (L.width + 10, L.height), (0, 0, 0, 0))
                bg = Image.new("RGBA", L.size, (0, 0, 0, 120)); L2.alpha_composite(bg); L2.alpha_composite(L)
                paste_alpha(im, L2, (CX0 + CW - L2.width - 18, CY0 + CH - L2.height - 14), p * 0.9)
            if b.get("tag"):
                f = F(SANS, 40); tw = f.getlength(b["tag"]); L = Image.new("RGBA", (int(tw + 60), 76), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                ld.rounded_rectangle([0, 0, L.width - 1, 75], 38, fill=YEL + (255,)); ld.text((L.width / 2, 38), b["tag"], font=f, fill=NBG, anchor="mm")
                q = back(min(1, max(0, tb - 0.25) / 0.35), 2.2)
                if q > 0: L = L.resize((max(1, int(L.width * q)), max(1, int(L.height * q))), Image.BILINEAR); paste_alpha(im, L, (CX0 + 30, CY0 + 30), min(1, q))
            ty = CY0 + CH + 95
        else:
            ty = 640
        if b.get("big"):
            q = ease((tb - 0.15) / 0.45); f = fitfont(SANS, b["big"], 960, 210 if not n else 150)
            if q > 0:
                f = fitfont(SANS, b["big"], 960, 210 if not n else 150); L = text_layer(b["big"], f, YEL, stroke=8, sfill=(0, 0, 0)); s = 1.35 - 0.35 * back(q)
                L = L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BILINEAR)
                paste_alpha(im, L, (W / 2 - L.width / 2, ty + (f.size * 0.55 if n else 120) - L.height / 2), min(1, q * 1.4))
            ty += f.size * 1.45 if n else 330
        if cap:
            longest = max(cap, key=len); f = fitfont(SANS, longest, 960, 84 if n else 92, 44)
            for i, ln in enumerate(cap):
                q = ease((tb - 0.1 - i * 0.18) / 0.4)
                if q <= 0: continue
                col = YEL if i == b.get("hl", -1) else WHT
                L = text_layer(ln, f, col, stroke=6, sfill=(0, 0, 0)); paste_alpha(im, L, (W / 2 - L.width / 2, ty + i * f.size * 1.18 - L.height / 2 + (1 - q) * 40), q)
        if last:
            q = ease((tb - 1.2) / 0.5)
            if q > 0:
                f = F(SANS, 48); txt = "Takip et · Her gün 1 bilgi"; tw = f.getlength(txt)
                L = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
                ld.rounded_rectangle([(W - tw) / 2 - 50, 20, (W + tw) / 2 + 50, 130], 55, fill=(0, 0, 0, 140), outline=YEL, width=6)
                ld.text((W / 2, 75), txt, font=f, fill=WHT, anchor="mm"); paste_alpha(im, L, (0, 1440), q)
        else:
            d.text((W / 2, 1600), "#" + self.spec["id"].split("-")[0] + "  ·  " + self.spec.get("tag", ""), font=F(SANS, 32), fill=MUT, anchor="mm")
        return im
    def post(self, img, t, tb, bd, bi):
        if bi and tb < 0.12: img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.35 * (1 - tb / 0.12))
        return img

def main():
    spec = json.load(open(sys.argv[1])); audio, out = sys.argv[2], sys.argv[3]
    arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    assets, media, prev = arg("--assets", "assets"), arg("--media", "media"), arg("--preview")
    D = float(arg("--intro", "0")); body = arg("--body", audio); HOOK = "--hook" in sys.argv
    T = timing(body, spec["beats"])
    if D > 0:
        T["starts"] = [x + D for x in T["starts"]]; T["ends"] = [x + D for x in T["ends"]]
        T["words"] = [[x + D for x in w] for w in T["words"]]; T["end"] += D; T["dur"] += D
    T["intro"] = D; json.dump(T, open(out + ".timing.json", "w"))
    global R_GRAD
    g = Image.new("L", (1, H)); g.putdata([int(max(0, (y - 1000) / 920) * 140) for y in range(H)]); R_GRAD = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [g.resize((W, H))])
    R = Foto(spec, T, media); brand = Brand(Image.open(f"{assets}/logo-navy.png").convert("RGBA"), R.header)
    starts = [0.0] + T["starts"][1:]; ends = starts[1:] + [T["end"]]
    def frame(t):
        bi = max(i for i in range(len(starts)) if starts[i] <= t + 1e-6); tb = t - starts[bi]; bd = ends[bi] - starts[bi]
        if bi == 0: tb = (t + 0.9) if HOOK else max(0.0, t - T["intro"]) + 0.9
        im = R.frame(t, bi, max(0, tb), bd); brand.draw(im, t, dict(T, intro=0.0) if HOOK else T)
        return R.post(im.convert("RGB"), t, max(0, tb), bd, bi)
    if prev:
        os.makedirs(prev, exist_ok=True)
        for bi in range(len(starts)): frame(min(ends[bi] - 0.3, starts[bi] + 1.6)).save(f"{prev}/p{bi}.jpg", quality=80)
        frame(0.6).save(f"{prev}/intro.jpg", quality=80); print(json.dumps(T)); return
    files = []
    for bi in range(len(starts)):
        fn = f"{out}.s{bi}.mp4"; tmp = fn[:-4] + ".part.mp4"
        if os.path.exists(fn): files.append(fn); continue
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "22", "-maxrate", "7M", "-bufsize", "14M", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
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
