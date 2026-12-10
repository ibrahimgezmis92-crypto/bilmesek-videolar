"""Content specs for videos 13-24 (second batch)."""
import json
from specs import CTA

SPECS = [
# ---------------- PLAYER CARD (new) ----------------
{"id": "13-ronaldo-veda", "tpl": "kart", "title": "Ronaldo milli takıma veda etti",
 "card": {"name": "RONALDO", "num": "7", "stats": [["234", "MAÇ"], ["146", "GOL"], ["6+6", "TURNUVA"], ["3", "KUPA"]]},
 "beats": [
  {"say": "Bilmesek de olur ama… Cristiano Ronaldo, milli takım formasını yirmi üç yıl sonra bıraktı.",
   "v": {"k": "intro", "pre": "Cristiano Ronaldo", "main": "7 NUMARAYI BIRAKTI", "sub": "23 yıl sonra · 5 Kasım 2026"}},
  {"say": "Portekiz'le iki yüz otuz dört maça çıktı. Bu, erkek futbolunda dünya rekoru.",
   "v": {"k": "card", "big": ["234", "MAÇ"], "n": 1, "badge": "DÜNYA REKORU", "cap": "Erkek futbolunda en çok milli maç"}},
  {"say": "Attığı gol sayısı ise yüz kırk altı. Bu da dünya rekoru.",
   "v": {"k": "card", "big": ["146", "GOL"], "n": 2, "badge": "BU DA REKOR", "cap": "Milli takımda en çok gol"}},
  {"say": "Altı Dünya Kupası'nda ve altı Avrupa Şampiyonası'nda oynadı.",
   "v": {"k": "card", "big": ["12", "TURNUVA"], "n": 3, "cap": "6 Dünya Kupası + 6 Avrupa Şampiyonası"}},
  {"say": "Ve milli takımla üç kupa kazandı.",
   "v": {"k": "card", "big": ["3", "KUPA"], "n": 4, "badge": "EFSANE", "cap": "Euro 2016 + 2 Uluslar Ligi"}},
  {"say": "Sence Ronaldo mu, Messi mi? " + CTA,
   "v": {"k": "cta", "lines": ["Ronaldo mu,", "Messi mi?"]}}]},

{"id": "14-messi-final", "tpl": "kart", "title": "Messi: en yaşlı finalist",
 "card": {"name": "MESSI", "num": "10", "stats": [["39", "YAŞ"], ["3", "FİNAL"], ["2.", "OYUNCU"]]},
 "beats": [
  {"say": "Bilmesek de olur ama… Messi, Dünya Kupası finalinde oynayan en yaşlı futbolcu oldu.",
   "v": {"k": "intro", "pre": "Lionel Messi", "main": "EN YAŞLI FİNALİST", "sub": "2026 Dünya Kupası"}},
  {"say": "İspanya'ya karşı finale çıktığında otuz dokuz yaş, yirmi beş günlüktü.",
   "v": {"k": "card", "big": ["39", "YAŞ"], "n": 1, "badge": "REKOR", "cap": "39 yaş 25 gün"}},
  {"say": "Ayrıca üç Dünya Kupası finalinde oynayan ikinci futbolcu oldu.",
   "v": {"k": "card", "big": ["3", "FİNAL"], "n": 2, "cap": "2014 · 2022 · 2026"}},
  {"say": "Ondan önce bunu sadece Brezilyalı Cafu başarmıştı.",
   "v": {"k": "card", "big": ["2.", "OYUNCU"], "n": 3, "badge": "CAFU'DAN SONRA", "cap": "3 finalde oynayan ikinci isim"}},
  {"say": "Ama kupayı, Ferran Torres'in yüz altıncı dakika golüyle İspanya kazandı.",
   "v": {"k": "card", "big": ["106'", "DAKİKA"], "n": 3, "badge": "İSPANYA 1-0", "cap": "Gol: Ferran Torres"}},
  {"say": "Sence Messi bir Dünya Kupası daha oynar mı? " + CTA,
   "v": {"k": "cta", "lines": ["Messi bir Dünya", "Kupası daha", "oynar mı?"]}}]},

{"id": "15-salah", "tpl": "kart", "title": "Salah artık Trabzonspor'da",
 "card": {"name": "SALAH", "num": "11", "stats": [["442", "MAÇ"], ["257", "GOL"], ["3.", "GOLCÜ"], ["25.000", "TARAFTAR"]]},
 "beats": [
  {"say": "Bilmesek de olur ama… Mohamed Salah artık Trabzonspor'da.",
   "v": {"k": "intro", "pre": "Liverpool'dan Trabzon'a", "main": "MOHAMED SALAH", "sub": "2 yıllık imza"}},
  {"say": "Liverpool'da dokuz sezon geçirdi ve dört yüz kırk iki maça çıktı.",
   "v": {"k": "card", "big": ["442", "MAÇ"], "n": 1, "cap": "9 sezon Liverpool"}},
  {"say": "Bu maçlarda iki yüz elli yedi gol attı.",
   "v": {"k": "card", "big": ["257", "GOL"], "n": 2, "badge": "GOL MAKİNESİ"}},
  {"say": "Ve kulübün tüm zamanların üçüncü golcüsü olarak ayrıldı.",
   "v": {"k": "card", "big": ["3.", "SIRA"], "n": 3, "badge": "LIVERPOOL EFSANESİ", "cap": "Kulübün tüm zamanların 3. golcüsü"}},
  {"say": "Trabzon'a geldiğinde, kendi deyişiyle onu yirmi beş bin kişi karşıladı.",
   "v": {"k": "card", "big": ["25.000", "TARAFTAR"], "n": 4, "cap": "\"Daha önce böyle karşılama görmedim\""}},
  {"say": "Sence Salah Süper Lig'de gol kralı olur mu? " + CTA,
   "v": {"k": "cta", "lines": ["Salah gol kralı", "olur mu?"]}}]},

# ---------------- NAVY ----------------
{"id": "16-ispanya", "tpl": "navy", "title": "İspanya'nın tarihi çifte şampiyonluğu", "tag": "DÜNYA KUPASI", "beats": [
  {"say": "Bilmesek de olur ama… İspanya, futbol tarihinde bir ilke imza attı.",
   "v": {"k": "text", "pre": "İspanya", "main": "TARİHİ BİR İLK", "sub": "2026 Dünya Kupası"}},
  {"say": "Erkeklerde ve kadınlarda aynı anda dünya şampiyonu olan ilk ülke oldu.",
   "v": {"k": "text", "pre": "Aynı anda dünya şampiyonu", "main": "ERKEK + KADIN", "sub": "bunu yapan ilk ülke"}},
  {"say": "Kadınlar iki bin yirmi üçte, erkekler de iki bin yirmi altıda kazandı.",
   "v": {"k": "rank", "pre": "Dünya Kupası zaferleri", "rows": ["Kadınlar · 2023", "Erkekler · 2026"]}},
  {"say": "Finalde Arjantin'i, uzatmanın yüz altıncı dakikasında Ferran Torres'in golüyle bir sıfır yendi.",
   "v": {"k": "score", "a": ["İSPANYA", "1"], "b": ["ARJANTİN", "0"], "note": "106' Ferran Torres · 19 Temmuz 2026"}},
  {"say": "Turnuva boyunca sekiz maçta kalesinde sadece bir gol gördü.",
   "v": {"k": "counter", "pre": "8 maçta yenilen gol", "from": 9, "to": 1, "fmt": "{:.0f}", "sub": "bütün turnuvada"}},
  {"say": "Sence iki bin otuzda kupayı kim kazanır? " + CTA,
   "v": {"k": "cta", "lines": ["2030'da kupayı", "kim kazanır?"]}}]},

{"id": "17-leao", "tpl": "navy", "title": "Rafael Leão: Galatasaray'ın 7. Portekizlisi", "tag": "TRANSFER", "beats": [
  {"say": "Bilmesek de olur ama… Rafael Leao, Galatasaray tarihinin yedinci Portekizli futbolcusu.",
   "v": {"k": "text", "pre": "Rafael Leão", "main": "7. PORTEKİZLİ", "sub": "Galatasaray tarihinde"}},
  {"say": "Galatasaray, Milan'a otuz sekiz milyon avro bonservis ödedi.",
   "v": {"k": "counter", "pre": "Milan'a ödenen bonservis", "from": 0, "to": 38, "fmt": "{:.0f} milyon €", "sub": "sabit bedel"}},
  {"say": "Leao, Milan'la iki bin yirmi bir yirmi iki sezonunda İtalya'da şampiyon oldu.",
   "v": {"k": "text", "pre": "2021-22 sezonu", "main": "SERİE A ŞAMPİYONU", "sub": "Milan ile"}},
  {"say": "Aynı sezon, ligin en değerli oyuncusu seçildi.",
   "v": {"k": "text", "pre": "Aynı sezon", "main": "LİGİN EN DEĞERLİSİ", "sub": "Serie A MVP"}},
  {"say": "Sence Leao Süper Lig'de fark yaratır mı? " + CTA,
   "v": {"k": "cta", "lines": ["Leão fark", "yaratır mı?"]}}]},

{"id": "18-google", "tpl": "navy", "title": "2025'te Google'da en çok ne aradık?", "tag": "TRENDLER", "beats": [
  {"say": "Bilmesek de olur ama… iki bin yirmi beşte Türkiye'de Google'da en çok aranan kelime belli oldu.",
   "v": {"k": "text", "pre": "2025'te Türkiye'de Google'da", "main": "EN ÇOK ARANAN", "sub": "kelime hangisi?"}},
  {"say": "Birinci sırada Google'ın yapay zekâsı Gemini var.",
   "v": {"k": "text", "pre": "1. sırada", "main": "GEMİNİ", "sub": "Google'ın yapay zekâsı"}},
  {"say": "Onu İstanbul Depremi ve dizi Eşref Rüya izledi.",
   "v": {"k": "rank", "pre": "2025'in en çok arananları", "rows": ["Gemini", "İstanbul Depremi", "Eşref Rüya"]}},
  {"say": "En çok aranan isim ise Osimhen oldu.",
   "v": {"k": "text", "pre": "En çok aranan isim", "main": "OSİMHEN", "sub": "Galatasaray"}},
  {"say": "Tariflerde zirve, Spoonful tarifinin oldu.",
   "v": {"k": "text", "pre": "En çok aranan tarif", "main": "SPOONFUL", "sub": "ikinci: 100 kişilik mercimek çorbası"}},
  {"say": "Sen en son Google'da ne aradın? " + CTA,
   "v": {"k": "cta", "lines": ["En son Google'da", "ne aradın?"]}}]},

# ---------------- GEN Z DM ----------------
{"id": "19-messi-yamal", "tpl": "genz", "title": "Messi bebek Yamal'ı yıkamış", "beats": [
  {"say": "Bilmesek de olur ama… Messi, bebekken Lamine Yamal'ı yıkamıştı.", "msg": ["Messi, bebekken Lamine Yamal'ı yıkamış", "🛁"],
   "after": [[0.6, "R", "ne alakaa", "😭"]], "sticker": [0.0, "BEKLE NE?", "😳"]},
  {"say": "Yıl iki bin yedi. Barcelona'da bir yardım takvimi için fotoğraf çekiliyordu.", "msg": ["2007'de Barcelona'da yardım takvimi çekimi", "📸"]},
  {"say": "Kurayla seçilen bebek, altı aylık Lamine Yamal'dı. Messi ise yirmi yaşındaydı.", "msg": ["kurayla seçilen bebek 6 aylık Yamal, Messi 20 yaşında", "👶"],
   "after": [[0.4, "R", "kader resmen", "🥹"]]},
  {"say": "On dokuz yıl sonra ikisi, Dünya Kupası finalinde rakip oldu.", "msg": ["19 yıl sonra Dünya Kupası finalinde rakip oldular", "🏆"],
   "sticker": [0.6, "PLOT TWIST", "🌀"]},
  {"say": "Kupayı da Yamal'ın İspanya'sı kazandı.", "msg": ["kupayı da Yamal'ın İspanya'sı kazandı", "🇪🇸"],
   "after": [[0.4, "R", "Messi'ye üzüldüm", "🥲"]]},
  {"say": "Sence Yamal, Messi'yi geçer mi? " + CTA, "msg": ["sence Yamal Messi'yi geçer mi? yorumlara yaz", "👇"]}]},

{"id": "20-internet", "tpl": "genz", "title": "Günde 7 saat internet", "beats": [
  {"say": "Bilmesek de olur ama… Türkiye'de günde ortalama yedi saat internette geçiriyoruz.", "msg": ["Türkiye'de günde ortalama 7 saat internetteyiz", "📱"],
   "after": [[0.6, "R", "bu az bile", "💀"]], "sticker": [0.0, "BEKLE NE?", "😳"]},
  {"say": "Bu, uyanık geçen zamanın neredeyse yarısı demek.", "msg": ["uyanık geçen zamanın neredeyse yarısı", "⏰"]},
  {"say": "Peki Google'da en çok ne arıyoruz?", "msg": ["peki Google'da en çok ne arıyoruz?", "🔍"],
   "after": [[0.4, "R", "kesin dizi", "👀"]]},
  {"say": "Cevap: hava durumu.", "msg": ["cevap: hava durumu", "🌦️"], "sticker": [0.3, "PLOT TWIST", "🌀"]},
  {"say": "Yani pencereden bakmak yerine Google'a soruyoruz.", "msg": ["yani pencereden bakmak yerine Google'a soruyoruz", "🪟"],
   "after": [[0.4, "R", "suçlu hissettim", "😭"]]},
  {"say": "Sen günde kaç saat telefondasın? " + CTA, "msg": ["sen günde kaç saat telefondasın? yorumlara yaz", "👇"]}]},

# ---------------- KINETIC ----------------
{"id": "21-black-friday", "tpl": "kinetic", "title": "Black Friday adı nereden geliyor?", "beats": [
  {"say": "Bilmesek de olur ama… Black Friday adı indirimden gelmiyor.", "prop": "?",
   "show": "BİLMESEK DE OLUR AMA… | BLACK FRIDAY ADI | İNDİRİMDEN* GELMİYOR"},
  {"say": "Bu adı, Philadelphia polisi taktı.", "prop": "🚓",
   "show": "BU ADI, | PHILADELPHIA* POLİSİ | TAKTI"},
  {"say": "Şükran Günü'nün ertesi gün şehre akın eden kalabalık, trafiği kilitliyordu.", "prop": "🚗",
   "show": "ŞÜKRAN GÜNÜ'NÜN ERTESİ GÜN | ŞEHRE AKIN EDEN | KALABALIK, | TRAFİĞİ KİLİTLİYORDU*"},
  {"say": "Polisler için o gün kapkaraydı: Kara Cuma.", "prop": "🖤",
   "show": "POLİSLER İÇİN | O GÜN KAPKARAYDI: | KARA* CUMA*"},
  {"say": "Türkiye'de ise adı Efsane Cuma oldu, bu yıl yirmi yedi Kasım'da.", "prop": "27",
   "show": "TÜRKİYE'DE İSE ADI | EFSANE CUMA* OLDU, | BU YIL | 27*~2 KASIM'DA*"},
  {"say": "Sen bu yıl ne almayı düşünüyorsun? " + CTA, "prop": "bubble",
   "show": "SEN BU YIL | NE ALMAYI DÜŞÜNÜYORSUN?* | YORUMLARA YAZ, | TAKİP ETMEYİ UNUTMA!*"}]},

{"id": "22-dunya-kupasi", "tpl": "kinetic", "title": "Rekor Dünya Kupası", "beats": [
  {"say": "Bilmesek de olur ama… iki bin yirmi altı Dünya Kupası, seyirci rekoru kırdı.", "prop": "🏟️",
   "show": "BİLMESEK DE OLUR AMA… | 2026*~4 DÜNYA KUPASI, | SEYİRCİ REKORU* KIRDI"},
  {"say": "Statlara altı milyon sekiz yüz binden fazla kişi geldi.", "prop": "6,8M",
   "show": "STATLARA | 6.800.000+*~5 | FAZLA KİŞİ GELDİ"},
  {"say": "Turnuva Amerika, Kanada ve Meksika'da oynandı.", "prop": "🌎",
   "show": "TURNUVA | ABD, KANADA* | VE MEKSİKA'DA* | OYNANDI"},
  {"say": "İlk kez kırk sekiz takım katıldı.", "prop": "48",
   "show": "İLK KEZ | 48*~2 TAKIM | KATILDI"},
  {"say": "Finali İspanya kazandı, gol kralı Mbappé oldu.", "prop": "🏆",
   "show": "FİNALİ | İSPANYA* KAZANDI, | GOL KRALI | MBAPPÉ* OLDU"},
  {"say": "Sen hangi maçı statta izlemek isterdin? " + CTA, "prop": "bubble",
   "show": "SEN HANGİ MAÇI | STATTA İZLEMEK İSTERDİN?* | YORUMLARA YAZ, | TAKİP ETMEYİ UNUTMA!*"}]},

# ---------------- VINTAGE ----------------
{"id": "23-noel-baba", "tpl": "vintage", "title": "Noel Baba aslında Antalyalı", "beats": [
  {"say": "Bilmesek de olur ama… Noel Baba aslında Antalyalı.",
   "v": {"k": "headline", "lines": ["NOEL BABA", "ANTALYALI ÇIKTI!"], "stamp": "ŞAŞIRTICI"}},
  {"say": "Gerçek adı Aziz Nikolaos. Üçüncü yüzyılda, bugünkü Kaş yakınlarındaki Patara'da doğdu.",
   "v": {"k": "date", "label": "— DOĞUM YERİ —", "date": "PATARA", "caption": ["Bugünkü Kaş yakınları", "M.S. 3. yüzyıl"]}},
  {"say": "Sonra Myra'ya, yani bugünkü Demre'ye geçti ve burada piskopos oldu.",
   "v": {"k": "big", "pre": "Görev yeri:", "big": "MYRA = DEMRE", "note": "Myra Piskoposu Aziz Nikolaos"}},
  {"say": "Çocukları ve denizcileri koruduğuna inanılıyordu.",
   "v": {"k": "big", "pre": "İnanışa göre", "big": "KORUYUCU AZİZ", "note": "çocukların ve denizcilerin"}},
  {"say": "Bugünkü kırmızı kıyafetli Noel Baba imajı ise, yüzyıllar sonra reklamlarla yaygınlaştı.",
   "v": {"k": "board", "title": "NOEL BABA: GERÇEK vs İMAJ", "rows": [["AZİZ NİKOLAOS", "M.S. 3. YY"], ["KIRMIZI İMAJ", "REKLAMLAR"]], "hl": 1}},
  {"say": "Yılbaşında Demre'ye gider miydin? " + CTA,
   "v": {"k": "cta", "lines": ["Yılbaşında Demre'ye", "gider miydin?"]}}]},

{"id": "24-desibel", "tpl": "vintage", "title": "Dünyanın en gürültülü tribünü", "beats": [
  {"say": "Bilmesek de olur ama… bir zamanlar dünyanın en gürültülü tribünü İstanbul'daydı.",
   "v": {"k": "headline", "lines": ["DÜNYANIN EN", "GÜRÜLTÜLÜ TRİBÜNÜ", "İSTANBUL'DA!"], "stamp": "REKOR!"}},
  {"say": "Yıl iki bin on bir, Galatasaray Fenerbahçe derbisi.",
   "v": {"k": "date", "label": "— DERBİ GÜNÜ —", "date": "MART 2011", "caption": ["Galatasaray – Fenerbahçe"]}},
  {"say": "Guinness hakemleri tribündeki sesi, yüz otuz bir virgül yetmiş altı desibel ölçtü.",
   "v": {"k": "big", "pre": "Guinness ölçümü:", "big": "131,76 dB", "note": "tezahüratla ulaşılan en yüksek ses"}},
  {"say": "Bu ses, bir rock konserinden bile yüksek.",
   "v": {"k": "board", "title": "SES KARŞILAŞTIRMASI", "rows": [["ROCK KONSERİ", "≈115 dB"], ["TRİBÜN 2011", "131,76"]], "hl": 1}},
  {"say": "Rekor iki yıl sonra, Amerika'da bir NFL maçında kırıldı.",
   "v": {"k": "date", "label": "— REKOR KIRILDI —", "date": "2013", "caption": ["Seattle, NFL maçı", "136,6 desibel"]}},
  {"say": "Sence en gürültülü tribün hangisi? " + CTA,
   "v": {"k": "cta", "lines": ["En gürültülü", "tribün hangisi?"]}}]},
]

def check():
    for s in SPECS:
        if s["tpl"] == "kinetic":
            for b in s["beats"]:
                n = len(b["say"].split()); m = 0
                for tok in b["show"].split():
                    if tok == "|": continue
                    t = tok.replace("*", "")
                    m += int(t.split("~")[1]) if "~" in t else 1
                if n != m: print("MISMATCH", s["id"], n, m, b["say"])

if __name__ == "__main__":
    check()
    json.dump(SPECS, open("specs2.json", "w"), ensure_ascii=False, indent=1)
    for s in SPECS: print(s["id"], sum(len(b["say"].split()) for b in s["beats"]), "words")
