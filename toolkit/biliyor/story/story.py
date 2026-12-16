"""Bilmesek De Olur - story teaser cards (1080x1920), one per reel."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1080, 1920
if os.name == "nt":  # Windows sunucu: fontlar %USERPROFILE%\tools\fonts, assets depoda
    _F = os.path.expandvars(r"%USERPROFILE%\tools\fonts\\")
    _R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    A = os.path.join(_R, "bdo", "assets") + os.sep
    ARC, SANS, SERIF, EMO = A + "arc.ttf", _F + "LiberationSans-Bold.ttf", _F + "LiberationSerif-Bold.ttf", _F + "NotoColorEmoji.ttf"
    OUT = os.path.join(_R, "story", "out")
else:
    FT = "/usr/share/fonts/truetype/"
    ARC = FT + "google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
    SANS = FT + "liberation/LiberationSans-Bold.ttf"
    SERIF = FT + "liberation/LiberationSerif-Bold.ttf"
    EMO = FT + "noto/NotoColorEmoji.ttf"
    A = "/home/claude/biliyor/bdo/assets/"
    OUT = "/home/claude/biliyor/story/out"

LIME, PINK, NAVY, NAVY2, YEL = (205, 255, 64), (255, 77, 141), (12, 20, 36), (22, 34, 58), (255, 201, 51)
PAPER, INK = (234, 218, 184), (40, 30, 20)

# (order, id, template, hook, emoji)
POSTS = [
    (1, "08-cay", "navy", "Dünyada en çok çay içen ülke hangisi?", "☕"),
    (2, "04-muz", "genz", "Muz radyoaktif mi?", "🍌"),
    (3, "02-tunel", "vintage", "Dünyanın en eski 2. yeraltı hattı nerede?", "🚋"),
    (4, "11-chimborazo", "kinetic", "Uzaya en yakın dağ Everest mi?", "🏔️"),
    (5, "01-ogretmenler-gunu", "vintage", "Öğretmenler Günü neden 24 Kasım?", "🍎"),
    (6, "06-ahtapot", "genz", "Ahtapotun kaç kalbi var?", "🐙"),
    (7, "09-bogaz", "navy", "Boğaz hangi yöne akıyor?", "🌊"),
    (8, "12-kar", "kinetic", "Kar gerçekten beyaz mı?", "❄️"),
    (9, "03-lale-cilginligi", "vintage", "Bir çiçeğe ev parası verilir mi?", "🌷"),
    (10, "05-bal", "genz", "Bal bozulur mu?", "🍯"),
    (11, "07-fenerbahce", "navy", "EuroLeague'i kazanan ilk Türk takımı?", "🏀"),
    (12, "10-ronaldo", "kinetic", "6 Dünya Kupası'nda gol atan futbolcu kim?", "⚽"),
    (13, "13-ronaldo-veda", "navy", "Ronaldo milli takıma kaç golle veda etti?", "⚽"),
    (14, "14-messi-final", "navy", "Dünya Kupası finalinde oynayan en yaşlı futbolcu kim?", "🏆"),
    (15, "15-salah", "navy", "Mohamed Salah artık hangi takımda?", "⚽"),
    (16, "16-ispanya", "navy", "Hangi ülke hem erkeklerde hem kadınlarda dünya şampiyonu?", "🏆"),
    (17, "17-leao", "navy", "Galatasaray Leão için kaç para ödedi?", "💶"),
    (18, "18-google", "navy", "2025'te Google'da en çok ne aradık?", "🔍"),
    (19, "19-messi-yamal", "genz", "Messi bebek Yamal'ı yıkamış mı?", "🛁"),
    (20, "20-internet", "genz", "Günde kaç saat internetteyiz?", "📱"),
    (21, "21-black-friday", "kinetic", "Black Friday adı nereden geliyor?", "🖤"),
    (22, "22-dunya-kupasi", "kinetic", "2026 Dünya Kupası'nı kaç kişi izledi?", "🏟️"),
    (23, "23-noel-baba", "vintage", "Noel Baba aslında nereli?", "🎅"),
    (24, "24-desibel", "vintage", "Dünyanın en gürültülü tribünü nerede?", "📣"),
]


def emoji(ch, size):
    f = ImageFont.truetype(EMO, 109)
    im = Image.new("RGBA", (320, 320), (0, 0, 0, 0))  # geniş tuval: FE0F'li emojiler kırpılmasın
    ImageDraw.Draw(im).text((160, 160), ch.replace("️", ""), font=f, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox())
    s = size / max(im.size)
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines


def fit(d, text, path, maxw, maxh, start=130):
    for s in range(start, 40, -4):
        f = ImageFont.truetype(path, s)
        ls = wrap(d, text, f, maxw)
        if len(ls) * s * 1.18 <= maxh and all(d.textlength(l, font=f) <= maxw for l in ls):
            return f, ls, s
    return f, ls, s


def background(tpl):
    if tpl == "navy":
        bg = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(bg)
        for i in range(-H, W + H, 160):
            d.polygon([(i, 0), (i + 60, 0), (i + 60 - H * 0.35, H), (i - H * 0.35, H)], fill=NAVY2)
        return bg, (255, 255, 255), YEL, ARC
    if tpl == "vintage":
        bg = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(bg)
        import random; r = random.Random(7)
        for _ in range(9000):
            x, y = r.randrange(W), r.randrange(H); c = r.randrange(-18, 10)
            d.point((x, y), fill=tuple(max(0, min(255, v + c)) for v in PAPER))
        for y in (120, 132, H - 132, H - 120): d.line([(70, y), (W - 70, y)], fill=INK, width=4 if y in (120, H - 120) else 2)
        return bg, INK, (170, 30, 30), SERIF
    # genz + kinetic: dark gradient with blurred colour blobs
    bg = Image.new("RGB", (W, H), (24, 14, 48)); d = ImageDraw.Draw(bg)
    blobs = [((180, 420), 420, (120, 60, 220)), ((900, 1350), 480, (255, 77, 141)), ((300, 1700), 380, (40, 140, 255))]
    if tpl == "kinetic": blobs = [((850, 380), 460, (205, 255, 64)), ((200, 1500), 500, (120, 60, 220))]
    for (x, y), r, c in blobs: d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    bg = bg.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new("RGB", (W, H), (10, 6, 22))
    bg = Image.blend(bg, dark, 0.35)
    return bg, (255, 255, 255), LIME, ARC


def card(order, pid, tpl, hook, emo, lab="BİLMESEK DE OLUR AMA…", txt="Cevabı yeni Reels'te", fn=None):
    bg, fg, acc, font = background(tpl)
    d = ImageDraw.Draw(bg)
    logo = Image.open(A + f"logo-{'genz' if tpl == 'kinetic' else tpl}.png").convert("RGBA")
    logo = logo.resize((380, int(380 * logo.height / logo.width)), Image.LANCZOS)
    bg.paste(logo, ((W - logo.width) // 2, 230), logo)
    y0 = 230 + logo.height + 70
    # small label
    lf = ImageFont.truetype(font if tpl != "vintage" else SERIF, 46)
    d.text((W / 2, y0), lab, font=lf, fill=acc, anchor="mm")
    # emoji
    e = emoji(emo, 220)
    bg.paste(e, ((W - e.width) // 2, y0 + 60), e)
    # hook
    ty = y0 + 60 + e.height + 50
    ph_top = H - 340 - 120 - 40
    f, lines, s = fit(d, hook, font, W - 160, ph_top - 50 - ty, 120)
    lh = int(s * 1.18)
    for i, l in enumerate(lines):
        d.text((W / 2, ty + i * lh + lh / 2), l, font=f, fill=fg, anchor="mm")
    # CTA pill (keep above bottom safe zone ~ H-340)
    cf = ImageFont.truetype(SANS, 54)
    tw = d.textlength(txt, font=cf); ew = 64
    pw, ph = tw + ew + 110, 120
    px, py = (W - pw) / 2, H - 340 - ph - 40
    pill_c = acc if tpl != "vintage" else INK
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=60, fill=pill_c)
    tc = NAVY if tpl != "vintage" else PAPER
    d.text((px + 55, py + ph / 2), txt, font=cf, fill=tc, anchor="lm")
    ee = emoji("👀", ew)
    bg.paste(ee, (int(px + 55 + tw + 18), int(py + (ph - ee.height) / 2)), ee)
    # arrow hint
    d.text((W / 2, py + ph + 60), "@bilmesekdeolur", font=ImageFont.truetype(SANS, 44), fill=fg, anchor="mm")
    if fn is None:
        os.makedirs(OUT, exist_ok=True)
        fn = f"{OUT}/hikaye-{order:02d}_{pid}.png"
    bg.save(fn, quality=92) if fn.lower().endswith(".jpg") else bg.save(fn)
    return fn


if __name__ == "__main__":
    import sys
    # Tek kapak: python story.py --kapak OUT.jpg "Soru?" "🏛️" [--tpl navy] [--etiket "..."] [--cta "..."]
    if sys.argv[1:2] == ["--kapak"]:
        a = sys.argv[2:]; out, hook, emo = a[0], a[1], a[2]
        opt = dict(zip(a[3::2], a[4::2]))
        print(card(0, "kapak", opt.get("--tpl", "navy"), hook, emo,
                   opt.get("--etiket", "BİLMESEK DE OLUR AMA…"), opt.get("--cta", "Cevabı videoda"), out))
        sys.exit()
    only = sys.argv[1:] and set(sys.argv[1:])
    for p in POSTS:
        if only and p[1] not in only: continue
        print(card(*p))
