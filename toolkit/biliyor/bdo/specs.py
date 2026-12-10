"""Content specs for the first 12 Bilmesek De Olur videos. Each beat = one spoken sentence group + its visual."""
import json

CTA = "Yorumlara yaz, takip etmeyi unutma!"

SPECS = [
# ---------------- VINTAGE ----------------
{"id": "01-ogretmenler-gunu", "tpl": "vintage", "title": "Öğretmenler Günü neden 24 Kasım?", "beats": [
  {"say": "Bilmesek de olur ama… Öğretmenler Günü neden yirmi dört Kasım?",
   "v": {"k": "headline", "lines": ["ÖĞRETMENLER GÜNÜ", "NEDEN 24 KASIM?"], "stamp": "SORU!"}},
  {"say": "Bin dokuz yüz yirmi sekizde, yeni harflerle okuma yazma seferberliği başladı: Millet Mektepleri.",
   "v": {"k": "date", "label": "— HARF DEVRİMİ —", "date": "1928", "caption": ["Yeni harflerle okuma-yazma:", "MİLLET MEKTEPLERİ"]}},
  {"say": "Atatürk'e bu okulların Başöğretmeni unvanı verildi.",
   "v": {"k": "big", "pre": "Atatürk'e verilen unvan:", "big": "BAŞÖĞRETMEN", "note": "Millet Mektepleri Başöğretmeni"}},
  {"say": "Bu unvan, yirmi dört Kasım bin dokuz yüz yirmi sekizde yayımlanan talimatnameyle resmileşti.",
   "v": {"k": "date", "label": "— RESMİLEŞTİ —", "date": "24 KASIM 1928", "caption": ["Millet Mektepleri Talimatnamesi", "yayımlandı"]}},
  {"say": "Bin dokuz yüz seksen birden beri de bu gün, Öğretmenler Günü olarak kutlanıyor.",
   "v": {"k": "big", "pre": "Ve", "big": "1981'DEN BERİ", "note": "her 24 Kasım: Öğretmenler Günü"}},
  {"say": "Senin unutamadığın öğretmenin kim? " + CTA,
   "v": {"k": "cta", "lines": ["Unutamadığın", "öğretmenin kim?"]}}]},

{"id": "02-tunel", "tpl": "vintage", "title": "Tünel: dünyanın en eski 2. yeraltı hattı", "beats": [
  {"say": "Bilmesek de olur ama… İstanbul'daki Tünel, dünyanın en eski ikinci yeraltı hattı!",
   "v": {"k": "headline", "lines": ["İSTANBUL'UN TÜNEL'İ", "DÜNYANIN EN ESKİ", "2. YERALTI HATTI"], "stamp": "REKOR!"}},
  {"say": "On yedi Ocak, bin sekiz yüz yetmiş beşte açıldı.",
   "v": {"k": "date", "label": "— AÇILIŞ —", "date": "17 OCAK 1875", "caption": ["Karaköy ile Beyoğlu arası"]}},
  {"say": "Ondan önce açılan tek yeraltı hattı, bin sekiz yüz altmış üçte Londra'daydı.",
   "v": {"k": "board", "title": "EN ESKİ YERALTI HATLARI", "rows": [["1. LONDRA", "1863"], ["2. İSTANBUL", "1875"]], "hl": 1}},
  {"say": "Fikir, Galata yokuşunu tırmanmaktan bıkan insanları gören bir Fransız mühendisten çıktı.",
   "v": {"k": "big", "pre": "Fikrin sahibi:", "big": "BİR FRANSIZ", "note": "mühendis, yokuştan bıkanları görünce"}},
  {"say": "Üstelik yüz elli yıldır hâlâ çalışıyor.",
   "v": {"k": "big", "pre": "Üstelik", "big": "150 YILDIR", "note": "hâlâ seferde"}},
  {"say": "Sen hiç Tünel'e bindin mi? " + CTA,
   "v": {"k": "cta", "lines": ["Sen hiç", "Tünel'e bindin mi?"]}}]},

{"id": "03-lale-cilginligi", "tpl": "vintage", "title": "Bir lale soğanı = bir ev", "beats": [
  {"say": "Bilmesek de olur ama… bir zamanlar tek bir lale soğanı, bir ev fiyatına çıkmıştı.",
   "v": {"k": "headline", "lines": ["TEK BİR LALE SOĞANI", "BİR EV FİYATINA!"], "stamp": "ÇILGINLIK"}},
  {"say": "Yıl bin altı yüz otuz yedi, yer Hollanda.",
   "v": {"k": "date", "label": "— HOLLANDA —", "date": "1637", "caption": ["Altın Çağ'ın en garip borsası"]}},
  {"say": "En gözde lale Semper Augustus'un bir soğanı için, on bin florin istendiği anlatılır.",
   "v": {"k": "big", "pre": "Semper Augustus soğanı:", "big": "10.000 FLORİN", "note": "istendiği anlatılır"}},
  {"say": "Bu para, Amsterdam'da kanal kenarında lüks bir ev almaya yetiyordu.",
   "v": {"k": "board", "title": "1637 FİYAT LİSTESİ", "rows": [["1 LALE SOĞANI", "10.000"], ["KANAL KENARI EV", "≈10.000"]], "hl": 0}},
  {"say": "Şubat bin altı yüz otuz yedide fiyatlar çöktü. Bu olay, tarihin ilk finansal balonlarından biri sayılıyor.",
   "v": {"k": "big", "pre": "Şubat 1637:", "big": "BALON PATLADI", "note": "ilk finansal balonlardan biri"}},
  {"say": "Sence bugünün lale soğanı ne? " + CTA,
   "v": {"k": "cta", "lines": ["Bugünün lale", "soğanı ne?"]}}]},

# ---------------- GEN Z DM ----------------
{"id": "04-muz", "tpl": "genz", "title": "Muz hafif radyoaktif", "beats": [
  {"say": "Bilmesek de olur ama… yediğin muz hafif radyoaktif.", "msg": ["yediğin muz hafif radyoaktif", "🍌"],
   "after": [[0.6, "R", "nasıl yani", "😳"]], "sticker": [0.0, "BEKLE NE?", "😳"]},
  {"say": "Muzda bolca potasyum var. Potasyumun çok küçük bir kısmı da, doğal olarak radyoaktif.", "msg": ["muzda bolca potasyum var, küçük bir kısmı doğal olarak radyoaktif", "⚛️"],
   "after": [[0.4, "R", "hemen bırakıyorum", "😭"]]},
  {"say": "Ama sakin ol: birkaç saatlik bir uçak yolculuğunda bile, yüzlerce muza denk radyasyon alıyorsun.", "msg": ["sakin ol: birkaç saatlik uçuşta yüzlerce muza denk radyasyon alıyorsun", "✈️"],
   "sticker": [1.2, "PLOT TWIST", "🌀"]},
  {"say": "Yani muz tamamen zararsız. Sadece, bilmesek de olur bir detay.", "msg": ["yani muz zararsız, sadece bilmesek de olur bir detay", "😎"]},
  {"say": "Senin bildiğin en garip bilgi ne? " + CTA, "msg": ["senin bildiğin en garip bilgi ne? yorumlara yaz", "👇"]}]},

{"id": "05-bal", "tpl": "genz", "title": "Bal neredeyse hiç bozulmaz", "beats": [
  {"say": "Bilmesek de olur ama… bal neredeyse hiç bozulmaz.", "msg": ["bal neredeyse hiç bozulmaz", "🍯"],
   "after": [[0.5, "R", "ciddi mi", "👀"]], "sticker": [0.0, "BEKLE NE?", "😳"]},
  {"say": "İçinde çok az su var ve asidik. Mikroplar balın içinde çoğalamıyor.", "msg": ["içinde çok az su var ve asidik, mikroplar çoğalamıyor", "🦠"]},
  {"say": "Mısır mezarlarında binlerce yıllık bal kalıntıları bile bulundu.", "msg": ["Mısır mezarlarında binlerce yıllık bal kalıntıları bulundu", "🏺"],
   "after": [[0.4, "R", "tadına baktılar mı", "😭"]]},
  {"say": "Arkeologların tadına baktığı hikâyesi ise, büyük ihtimalle bir efsane.", "msg": ["\"tadına baktılar\" hikâyesi ise büyük ihtimalle efsane", "🫠"],
   "sticker": [0.6, "EFSANE ALARMI", "🚨"]},
  {"say": "Senin mutfağında en eski ne var? " + CTA, "msg": ["senin mutfağında en eski ne var? yorumlara yaz", "👇"]}]},

{"id": "06-ahtapot", "tpl": "genz", "title": "Ahtapotun 3 kalbi var", "beats": [
  {"say": "Bilmesek de olur ama… ahtapotun üç kalbi var.", "msg": ["ahtapotun 3 kalbi var", "🐙"],
   "after": [[0.5, "R", "üç mü", "😳"]], "sticker": [0.0, "BEKLE NE?", "😳"]},
  {"say": "İkisi kanı solungaçlara pompalıyor, biri de vücudun geri kalanına.", "msg": ["ikisi kanı solungaçlara pompalıyor, biri vücudun geri kalanına", "🫀"]},
  {"say": "Kanı da mavi! Çünkü oksijeni, bakır içeren bir proteinle taşıyor.", "msg": ["kanı da mavi, oksijeni bakırlı bir proteinle taşıyor", "💙"],
   "after": [[0.5, "R", "mavi kan", "💀"]], "sticker": [0.2, "MAVİ KAN", "💙"]},
  {"say": "Üstelik yüzerken ana kalbi duruyor. O yüzden yüzmek yerine sürünmeyi tercih ediyor.", "msg": ["yüzerken ana kalbi duruyor, o yüzden sürünmeyi tercih ediyor", "🫠"]},
  {"say": "Sence en garip deniz canlısı hangisi? " + CTA, "msg": ["sence en garip deniz canlısı hangisi? yorumlara yaz", "👇"]}]},

# ---------------- NAVY CARD ----------------
{"id": "07-fenerbahce", "tpl": "navy", "title": "EuroLeague'i kazanan ilk Türk takımı", "tag": "BASKETBOL", "beats": [
  {"say": "Bilmesek de olur ama… EuroLeague'i kazanan ilk Türk takımı Fenerbahçe.",
   "v": {"k": "text", "pre": "EuroLeague'i kazanan", "main": "İLK TÜRK TAKIMI", "sub": "Fenerbahçe"}},
  {"say": "Yıl iki bin on yedi. Final Four, İstanbul'da oynandı.",
   "v": {"k": "counter", "pre": "Final Four", "from": 2000, "to": 2017, "fmt": "{:.0f}", "sub": "İstanbul · Sinan Erdem"}},
  {"say": "Finalde rakip, Yunan devi Olympiakos'tu.",
   "v": {"k": "text", "pre": "Finalde rakip:", "main": "OLYMPİAKOS", "sub": "Yunanistan"}},
  {"say": "Fenerbahçe maçı seksen altmış dörtle kazandı.",
   "v": {"k": "score", "a": ["FENERBAHÇE", "80"], "b": ["OLYMPİAKOS", "64"]}},
  {"say": "Böylece Türkiye'ye ilk EuroLeague kupasını getirdi.",
   "v": {"k": "text", "pre": "Türkiye'nin", "main": "İLK EUROLEAGUE KUPASI", "sub": "21 Mayıs 2017"}},
  {"say": "Sence sıradaki kupa kimden gelir? " + CTA,
   "v": {"k": "cta", "lines": ["Sıradaki kupa", "kimden gelir?"]}}]},

{"id": "08-cay", "tpl": "navy", "title": "En çok çay içen ülke Türkiye", "tag": "SAYILARLA", "beats": [
  {"say": "Bilmesek de olur ama… kişi başı en çok çay içen ülke İngiltere değil, Türkiye!",
   "v": {"k": "text", "pre": "Kişi başı en çok çay içen ülke", "strike": "İNGİLTERE", "main": "TÜRKİYE"}},
  {"say": "Kişi başı yılda, tam üç virgül on altı kilo.",
   "v": {"k": "counter", "pre": "Kişi başı, yılda", "from": 0, "to": 3.16, "fmt": "{:.2f} kg", "sub": "kaynak: Statista"}},
  {"say": "İkinci sıradaki İrlanda iki virgül on dokuz, İngiltere ise bir virgül doksan dört kiloda kalıyor.",
   "v": {"k": "bars", "pre": "Kişi başı çay (kg/yıl)", "rows": [["Türkiye", 3.16], ["İrlanda", 2.19], ["İngiltere", 1.94]]}},
  {"say": "Bu da kişi başı yılda yaklaşık bin üç yüz bardak demek.",
   "v": {"k": "counter", "pre": "Yılda yaklaşık", "from": 0, "to": 1300, "fmt": "{:,.0f} bardak", "sub": "kişi başı"}},
  {"say": "Sen günde kaç bardak içiyorsun? " + CTA,
   "v": {"k": "cta", "lines": ["Günde kaç", "bardak içiyorsun?"]}}]},

{"id": "09-bogaz", "tpl": "navy", "title": "Boğaz aynı anda iki yöne akıyor", "tag": "İSTANBUL", "beats": [
  {"say": "Bilmesek de olur ama… İstanbul Boğazı, aynı anda iki yöne akıyor.",
   "v": {"k": "text", "pre": "İstanbul Boğazı", "main": "İKİ YÖNE AKIYOR", "sub": "aynı anda"}},
  {"say": "Yüzeydeki akıntı, Karadeniz'den Marmara'ya doğru.",
   "v": {"k": "flow", "show": "top"}},
  {"say": "Derindeki akıntı ise tam tersi yönde: Marmara'dan Karadeniz'e.",
   "v": {"k": "flow", "show": "both"}},
  {"say": "Sebebi tuzluluk. Marmara'nın daha tuzlu ve ağır suyu, dipten akıyor.",
   "v": {"k": "text", "pre": "Sebebi:", "main": "TUZLULUK", "sub": "tuzlu su ağır, dibe çöker"}},
  {"say": "Sen bunu biliyor muydun? " + CTA,
   "v": {"k": "cta", "lines": ["Sen bunu", "biliyor muydun?"]}}]},

# ---------------- KINETIC ----------------
# show tokens: "WORD" (1 spoken word), "WORD~n" (covers n spoken words), "*" suffix = highlight, "|" = new chunk
{"id": "10-ronaldo", "tpl": "kinetic", "title": "Ronaldo: 6 farklı Dünya Kupası'nda gol", "beats": [
  {"say": "Bilmesek de olur ama… Cristiano Ronaldo, altı farklı Dünya Kupası'nda gol atan ilk futbolcu.", "prop": "6",
   "show": "BİLMESEK DE OLUR AMA… | CRISTIANO RONALDO | 6* FARKLI | DÜNYA KUPASI'NDA GOL ATAN | İLK* FUTBOLCU"},
  {"say": "İlk golünü iki bin altıda İran'a attı.", "prop": "2006",
   "show": "İLK GOLÜNÜ | 2006'DA*~3 İRAN'A ATTI"},
  {"say": "Sonra iki bin on, on dört, on sekiz ve yirmi iki.", "prop": "⚽",
   "show": "SONRA | 2010*~3 2014*~2 | 2018*~2 VE 2022*~2"},
  {"say": "İki bin yirmi altıda da Özbekistan'a iki gol attı.", "prop": "2026",
   "show": "2026'DA*~5 | ÖZBEKİSTAN'A | 2 GOL* ATTI"},
  {"say": "Yirmi yıl boyunca, oynadığı her turnuvada gol!", "prop": "20",
   "show": "20 YIL* BOYUNCA | OYNADIĞI HER | TURNUVADA GOL!*"},
  {"say": "Sence bu rekor kırılır mı? " + CTA, "prop": "bubble",
   "show": "SENCE BU | REKOR KIRILIR MI?* | YORUMLARA YAZ, | TAKİP ETMEYİ UNUTMA!*"}]},

{"id": "11-chimborazo", "tpl": "kinetic", "title": "Uzaya en yakın zirve Everest değil", "beats": [
  {"say": "Bilmesek de olur ama… dünyanın en yüksek dağı Everest.", "prop": "?",
   "show": "BİLMESEK DE OLUR AMA… | DÜNYANIN EN YÜKSEK DAĞI | EVEREST*"},
  {"say": "Ama uzaya en yakın zirve o değil!", "prop": "🚀",
   "show": "AMA UZAYA | EN YAKIN ZİRVE | O DEĞİL!*"},
  {"say": "Ekvador'daki Çimborazo'nun zirvesi, Dünya'nın merkezine Everest'ten yaklaşık iki kilometre daha uzak.", "prop": "2 km",
   "show": "EKVADOR'DAKİ | CHIMBORAZO'NUN* ZİRVESİ | DÜNYA'NIN MERKEZİNE | EVEREST'TEN YAKLAŞIK | 2 KM* DAHA UZAK"},
  {"say": "Çünkü Dünya tam yuvarlak değil, ekvatorda şişkin.", "prop": "🌍",
   "show": "ÇÜNKÜ DÜNYA | TAM YUVARLAK DEĞİL, | EKVATORDA ŞİŞKİN*"},
  {"say": "Çimborazo da tam o şişkinliğin üstünde.", "prop": "⛰️",
   "show": "CHIMBORAZO DA | TAM O | ŞİŞKİNLİĞİN ÜSTÜNDE*"},
  {"say": "Sen bunu biliyor muydun? " + CTA, "prop": "bubble",
   "show": "SEN BUNU | BİLİYOR MUYDUN?* | YORUMLARA YAZ, | TAKİP ETMEYİ UNUTMA!*"}]},

{"id": "12-kar", "tpl": "kinetic", "title": "Kar aslında beyaz değil", "beats": [
  {"say": "Bilmesek de olur ama… kar aslında beyaz değil.", "prop": "❄️",
   "show": "BİLMESEK DE OLUR AMA… | KAR ASLINDA | BEYAZ DEĞİL*"},
  {"say": "Her kar tanesi, şeffaf buz kristallerinden oluşur.", "prop": "💎",
   "show": "HER KAR TANESİ | ŞEFFAF* BUZ | KRİSTALLERİNDEN OLUŞUR"},
  {"say": "Peki neden beyaz görünüyor?", "prop": "?",
   "show": "PEKİ NEDEN | BEYAZ* GÖRÜNÜYOR?"},
  {"say": "Çünkü milyonlarca kristal, ışığı her yöne saçıyor.", "prop": "✨",
   "show": "ÇÜNKÜ MİLYONLARCA | KRİSTAL, | IŞIĞI HER YÖNE | SAÇIYOR*"},
  {"say": "Tüm renkler birlikte gözümüze ulaşınca da, beyaz görüyoruz.", "prop": "🌈",
   "show": "TÜM RENKLER | BİRLİKTE GÖZÜMÜZE | ULAŞINCA DA, | BEYAZ* GÖRÜYORUZ"},
  {"say": "Sizde ilk kar yağdı mı? " + CTA, "prop": "bubble",
   "show": "SİZDE İLK KAR | YAĞDI MI?* | YORUMLARA YAZ, | TAKİP ETMEYİ UNUTMA!*"}]},
]

def check():
    for s in SPECS:
        if s["tpl"] == "kinetic":
            for b in s["beats"]:
                n = len(b["say"].split())
                m = 0
                for tok in b["show"].split():
                    if tok == "|": continue
                    t = tok.rstrip("*")
                    m += int(t.split("~")[1].rstrip("*")) if "~" in t else 1
                if n != m: print("MISMATCH", s["id"], n, m, b["say"])

if __name__ == "__main__":
    check()
    json.dump(SPECS, open("specs.json", "w"), ensure_ascii=False, indent=1)
    for s in SPECS: print(s["id"], sum(len(b["say"].split()) for b in s["beats"]), "words")
