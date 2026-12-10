import os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bdo import F, SANS, SANS_R, NBG, NBG2, YEL, WHT, MUT, ARC

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "car"
os.makedirs(OUT, exist_ok=True)
LOGO = Image.open("assets/logo-navy.png").convert("RGBA")
CARD = (28, 42, 70)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def base(i, n):
    im = Image.new("RGB", (W, H), NBG); d = ImageDraw.Draw(im)
    for y in range(H):  # soft vertical gradient
        c = tuple(int(NBG[k] + (NBG2[k] - NBG[k]) * y / H) for k in range(3)); d.line([(0, y), (W, y)], fill=c)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W - 420, -260, W + 260, 420], fill=YEL + (38,)); im.paste(g.filter(ImageFilter.GaussianBlur(90)), (0, 0), g.filter(ImageFilter.GaussianBlur(90)))
    lg = LOGO.resize((210, int(210 * LOGO.height / LOGO.width))); im.paste(lg, (70, 60), lg)
    d = ImageDraw.Draw(im)
    if n:
        f = F(SANS, 34); t = f"{i}/{n}"; tw = d.textlength(t, font=f)
        d.rounded_rectangle([W - 70 - tw - 44, 78, W - 70, 136], 29, fill=CARD, outline=MUT, width=2)
        d.text((W - 70 - tw / 2 - 22, 107), t, font=f, fill=WHT, anchor="mm")
    for k in range(n):  # progress dots
        x = W / 2 + (k - (n - 1) / 2) * 34
        d.ellipse([x - 7, H - 62, x + 7, H - 48], fill=YEL if k == i - 1 else (70, 85, 115))
    return im, d

def head(d, kicker, title, y=230):
    f = F(SANS, 36); d.text((80, y), kicker.upper(), font=f, fill=YEL)
    ft = F(ARC, 78); ys = y + 60
    for ln in wrap(d, title, ft, W - 160): d.text((80, ys), ln, font=ft, fill=WHT); ys += 92
    return ys + 30

def row(d, y, name, desc, chip, hl=False):
    fd, fc = F(SANS_R, 38), F(SANS, 26)
    cw = d.textlength(chip, font=fc) + 40
    sz = 64
    while sz > 30 and d.textlength(name, font=F(ARC, sz)) > W - 232 - cw - 24: sz -= 2
    fn = F(ARC, sz)
    lines = wrap(d, desc, fd, W - 240); h = 40 + 70 + len(lines) * 50 + 28
    d.rounded_rectangle([80, y, W - 80, y + h], 28, fill=CARD, outline=YEL if hl else None, width=4 if hl else 0)
    d.text((116, y + 28), name, font=fn, fill=YEL if hl else WHT)
    d.rounded_rectangle([W - 116 - cw, y + 40, W - 116, y + 86], 23, fill=YEL); d.text((W - 116 - cw / 2, y + 63), chip, font=fc, fill=NBG, anchor="mm")
    yy = y + 112
    for ln in lines: d.text((116, yy), ln, font=fd, fill=MUT); yy += 50
    return y + h + 22

N = 7
# 1 cover
im, d = base(1, N)
f = F(SANS, 40); d.text((80, 330), "12 AYIN GİZLİ HİKÂYESİ", font=f, fill=YEL)
ft = F(ARC, 128); y = 400
for ln in ["Aralık", "neden", "“Aralık”?"]: d.text((80, y), ln, font=ft, fill=WHT); y += 145
fd = F(SANS_R, 44); y += 30
for ln in wrap(d, "Ay isimlerinin 4'ü sadece 81 yaşında. Gerisi Roma'dan ve Mezopotamya'dan geliyor.", fd, W - 160): d.text((80, y), ln, font=fd, fill=MUT); y += 58
fb = F(SANS, 42); t = "Kaydır  →"; tw = d.textlength(t, font=fb)
d.rounded_rectangle([80, 1130, 80 + tw + 80, 1215], 42, fill=YEL); d.text((120, 1172), t, font=fb, fill=NBG, anchor="lm")
im.save(f"{OUT}/1.jpg", quality=92)

# 2 1945
im, d = base(2, N); y = head(d, "1945'e kadar", "Takvimde Ekim, Kasım, Aralık ve Ocak yoktu")
for a, b in [("Teşrinievvel", "Ekim"), ("Teşrinisani", "Kasım"), ("Kânunuevvel", "Aralık"), ("Kânunusani", "Ocak")]:
    d.rounded_rectangle([80, y, W - 80, y + 120], 28, fill=CARD)
    d.text((116, y + 60), a, font=F(SANS_R, 46), fill=MUT, anchor="lm"); d.text((W / 2 + 60, y + 60), "→", font=F(SANS, 50), fill=YEL, anchor="mm")
    d.text((W - 116, y + 60), b, font=F(ARC, 56), fill=WHT, anchor="rm"); y += 140
fd = F(SANS_R, 36)
for ln in wrap(d, "Bu dört isim 10 Ocak 1945'te kabul edilen kanunla değişti.", fd, W - 160): d.text((80, y + 20), ln, font=fd, fill=WHT); y += 48
im.save(f"{OUT}/2.jpg", quality=92)

# 3 Turkish
im, d = base(3, N); y = head(d, "Öz Türkçe olanlar", "Sadece 3 ayın adı Türkçe")
y = row(d, y, "Ocak", "Eski Türkçe ‘otçak’: evde ateşin yakıldığı yer. Kışın kalbi.", "TÜRKÇE")
y = row(d, y, "Ekim", "Toprağa tohum ekme zamanı. Anadolu'da bu ay zaten böyle anılıyordu.", "TÜRKÇE")
y = row(d, y, "Aralık", "‘Ara’ demek: iki mevsimin, iki yılın arasında kalan ay.", "TÜRKÇE", hl=True)
im.save(f"{OUT}/3.jpg", quality=92)

# 4 Roman
im, d = base(4, N); y = head(d, "Roma'dan gelenler", "Tanrılar ve bir imparator")
y = row(d, y, "Mart", "Roma'nın savaş tanrısı Mars'tan. Roma'da yıl bu ayla başlıyordu.", "LATİNCE")
y = row(d, y, "Mayıs", "Roma takviminde Maius; adı tanrıça Maia ile ilişkilendirilir.", "LATİNCE")
y = row(d, y, "Ağustos", "Roma İmparatoru Augustus'un adını taşıyor.", "LATİNCE")
im.save(f"{OUT}/4.jpg", quality=92)

# 5 Mesopotamia
im, d = base(5, N); y = head(d, "Mezopotamya'dan gelenler", "Babil'den bugüne")
y = row(d, y, "Şubat · Nisan · Haziran · Eylül", "Süryanice yoluyla Türkçeye geçti; kökleri Akad ve Babil takvimlerine uzanıyor.", "SÜRYANİCE")
y = row(d, y, "Temmuz", "Mezopotamya'nın tanrısı Tammuz'un adı.", "ANTİK")
y = row(d, y, "Kasım", "Arapça ‘bölen’: yılı ikiye bölüp kışı başlatan gün.", "ARAPÇA")
im.save(f"{OUT}/5.jpg", quality=92)

# 6 English bonus
im, d = base(6, N); y = head(d, "Bonus: İngilizce", "December aslında ‘onuncu ay’")
for name, num, lat in [("September", "7", "septem"), ("October", "8", "octo"), ("November", "9", "novem"), ("December", "10", "decem")]:
    d.rounded_rectangle([80, y, W - 80, y + 118], 28, fill=CARD)
    d.text((116, y + 59), name, font=F(ARC, 52), fill=WHT, anchor="lm"); d.text((W / 2 + 120, y + 59), lat, font=F(SANS_R, 38), fill=MUT, anchor="mm")
    d.text((W - 116, y + 59), num, font=F(ARC, 64), fill=YEL, anchor="rm"); y += 136
fd = F(SANS_R, 36)
for ln in wrap(d, "Eski Roma'da yıl Mart'ta başlıyor ve 10 aydı. Ocak ve Şubat eklenince sıra iki kaydı.", fd, W - 160): d.text((80, y + 14), ln, font=fd, fill=WHT); y += 48
im.save(f"{OUT}/6.jpg", quality=92)

# 7 CTA
im, d = base(7, N)
f = F(ARC, 92); y = 330
for ln in ["En çok", "hangisi", "şaşırttı?"]: d.text((80, y), ln, font=f, fill=WHT); y += 108
fd = F(SANS_R, 44); y += 30
for ln in wrap(d, "Yorumlara yaz. Bunu bilmeyen birine gönder.", fd, W - 160): d.text((80, y), ln, font=fd, fill=MUT); y += 58
y += 60
for t, fill, tc in [("Kaydet, lazım olur", YEL, NBG), ("Takip et · @bilmesekdeolur", None, WHT)]:
    fb = F(SANS, 44); tw = d.textlength(t, font=fb)
    d.rounded_rectangle([80, y, 80 + tw + 90, y + 96], 48, fill=fill, outline=YEL, width=4); d.text((125, y + 48), t, font=fb, fill=tc, anchor="lm"); y += 126
im.save(f"{OUT}/7.jpg", quality=92)
print("ok")
