# Bilmesek De Olur — proje rehberi (her oturum bunu okur)

Kanal: Instagram @bilmesekdeolur + YouTube "Bilmesek De Olur" (UCmWGNDptghufq1_d7GUMwow).
Kullanıcı: İbrahim. Türkçe yanıt ver. Çalışma her zaman açık uzak masaüstü sunucusundan yürür; sunucu değişebilir, bu yüzden
her şey bu depoda tutulur.

## Kurulum (yeni oturumun ilk işi)
1. Bu depo `/home/claude/bilmesek-videolar` altında. Çalıştır: `bash toolkit/setup.sh`
   (araçları /home/claude/r, /home/claude/biliyor ve unpack9.py olarak yerleştirir).
   **Windows sunucu (16 Ara):** depo `C:\Users\Administrator\git\bilmesek-videolar`; Python/ffmpeg
   `%USERPROFILE%\tools\python` ve `%USERPROFILE%\tools\bin` (PATH'e ekle, `PYTHONUTF8=1`). Çalışma klasörü `~/work/vNNN`.
   JSON'u UTF-8 BOM'suz yaz (PowerShell Set-Content kullanma).
2. **Her video planlandıktan sonra** `bash toolkit/sync.sh "Video N: konu"` çalıştır →
   konular.txt, used_*.json, ab_test_*.json ve kod depoya işlenir. Böylece cihaz/oturum değişse
   de hiçbir kayıt kaybolmaz.
3. Tarayıcı: her zaman açık sunucudaki Chrome (Meta Business Suite + YouTube Studio
   "Bilmesek De Olur" açık). Saat dilimi **UTC** → Instagram saatini TR−3 gir; YouTube'da
   saat dilimi menüsünden (GMT+03:00) seç.
4. Bridge klasörü: o cihazdaki İndirilenler. DİKKAT: oturum hangi cihazda açıldıysa köprü o cihazdır; stok görüntü indirmek için o cihazın açık olması gerekir. En sağlıklısı oturumu her zaman açık sunucuda açmak. Kullanıcı yeni cihazda oturumu açıp
   + menüsünden "Add folder" ile ekler. Pexels paketleri oraya iner → device_stage_files.
5. Büyük video/medya dosyalarını depoya koyma; yalnızca toolkit ve kayıtlar.

## Claude Code skill'leri (`.claude/skills/`, 15 Ara)
Depoyla birlikte gelir; Claude Code bu klasörde açılınca otomatik yüklenir. Kaynaklar ve sürüm hash'leri `skills-lock.json`'da.
- **HyperFrames** (heygen-com/hyperframes, Apache-2.0): `/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry`,
  `/media-use`, `/style-sampling`, `/reverse-any-video`. HTML → MP4 animasyon. Ses için ElevenLabs akışımız kalır
  (media-use'un HeyGen/Gemini TTS'i API anahtarı ister, kullanma).
- **Remotion** (remotion-dev/skills): `remotion-*` 14 skill. Remotion lisansı tek kişi/küçük ekip için ücretsiz.
- **YouTube** (agricidaniel/claude-youtube, MIT): `/youtube hook|seo|shorts|ideate|analyze...`. `execution/` betikleri
  YouTube API anahtarı ister; anahtar girilmez, sadece metin tarafı kullanılır.
- Render için sunucuda Node.js 22+, FFmpeg ve Chromium/Chrome gerekir.
- Güncelleme: `npx skills update -p -y` (sonra commit). Yeni ekleme: `npx skills add <sahip>/<repo> -a claude-code --copy -y -s <skill>`.
- Skill'ler yalnızca araçtır; yukarıdaki ve aşağıdaki kanal kuralları (telif, sahne tekrarı yok, sıra dışı serisi formatı) geçerlidir.

## Kurallar (kullanıcının koyduğu)
- Domuz, alkol, sigara görseli yok. Futbol/siyaset tarafsız, siyasi konu yok.
- Gerçek kişi fotoğrafı/yayın klibi indirme. Telifli haber fotoğrafı yok.
- TikTok yok. ElevenLabs sandbox render yok; render yerelde. generations_count = 1.
- Bilgileri doğrula. ₺ yerine "TL". Açıklama kısa, en fazla 5 hashtag.
- Bir görseli asla iki kez kullanma: `r/used_media.json`, `r/used_slugs.json` (Pexels ID).
- Konu tekrarlama: `r/konular.txt` (100 konu).
- Şifre girme / hesap açma yok. Pazar günü kullanıcı bilgisayarı kapalı tutmayı sever.
- Animasyonlarda aynı sahneyi tekrar kullanma; her konuya kendi sahnesi.

## Futbol videoları (kullanıcı kararı, 12 Ara)
- Futbol içerikleri ESKİ "foto" konseptiyle yapılır (örnek: IG DgpzwdOhfyG, spec86): `python3 r/foto2.py spec.json ses.wav out.mp4 --media DIR --assets r/assets`.
  Spec: {"id":"N","tpl":"foto","tag":"FUTBOL","beats":[{"cap":[satır1,SATIR2],"say":..., "hl":1,"img":"x.jpg","big":"9"}]}.
- Görseller maçın oynandığı stadı/takımları göstermeli (ör. Kadıköy maçı → Şükrü Saracoğlu). Kaynak: Wikimedia Commons (CC BY / CC BY-SA, yazar + lisans açıklamaya yazılır), Pexels/Pixabay. Commons API ile PC Chrome'da paketle indir (commons_packN.bin).
- Haber sitesi videoları/fotoğrafları ve yayın görüntüleri KULLANILMAZ (telifli; telif ihtarı riski).

## Güncel format: "Sıra Dışı Yerler" serisi (renderer: biliyor/bdo/sira.py)
- Bölüm 1 Derinkuyu (98), Bölüm 2 Kekova (99), Bölüm 3 Salda (100, 10 Ara 12:30).
- Bölüm 4 Pamukkale Antik Havuzu (102, 11 Ara 12:30, YT pC0X6IF-GR0).
- Bölüm 5 Nemrut Dağı (104, 12 Ara 12:30, YT 9vFxW1B9lDw; n1-n4 klipleri kullanıldı).
- Bölüm 6 Sümela (106, 13 Ara 12:30, YT LoZ9nraNzGE; Pexels 33550575/64/65/66, 33576484).
- Bölüm 7 İshak Paşa (107, 15 Ara 12:30, YT iG2SBkQCNUc).
- Bölüm 8 Ani (109, 16 Ara 12:30, YT dd5j1GjKkKY; Commons fotoğrafları ffmpeg ile kayan klibe çevrildi: scale=-2:2100,crop=1080:1920 pan).
- Bölüm 9 Göbeklitepe (110, 16 Ara 22:00, YT TW53tE7C-34 + IG). İlk "animasyon + stok" karışık bölüm (aşağıya bak).
- 111: Malatya Pütürge 4,7 depremi (gündem, 16 Ara 19:45, YT nmedz4m_HNw + IG; AFAD 13:45, derinlik 9,7 km).
- Bölüm 10 Çatalhöyük (113, 17 Ara 13:00 için hazırlandı; onay bekliyor). Son kartta Bölüm 11 = Hattuşa Yerkapı tüneli.
- 17 Ara (onay geç geldi, saatler kaydırıldı; YT+IG planlı, sabit yorum görevleri kurulu): 112 Yerli Malı 16:00 (YT 1byWzqy-b3s,
  son kart "BU AKŞAM 21:00"), 114 Tuzlu Kahve 19:00 (fm_gnO3g4ds), 113 Çatalhöyük B10 21:00 (KyNraZEA99s), 115 Kestane 23:00 (Rzfq5ngivP0).
  Yarın 13:00 için Bölüm 11 Hattuşa (Yerkapı tüneli) sözü verildi.
- 18 Ara (YT+IG planlı, sabit yorum görevleri kurulu). IG: 116 Kış 12:30, 117 Hattuşa B11 13:00, 118 Ofsayt 19:00,
  119 Soğuk Ay 23:00. YT Google girişi geç geldiği için 116/117 kaydı: 116 Kış 15:30 (77dFMQuxxaU),
  117 Hattuşa B11 16:30 (zRAUkVSyZx4), 118 Ofsayt 19:00 (8ls2WF9bycM), 119 Soğuk Ay 23:00 (0TSh1Bx0vR4).
  117 son kartında söz: 19 Ara 13:00 Bölüm 12 Zeugma ("Sular altında kalan şehir").

## Kapaklar (16 Ara, kullanıcı isteği): her videoya ÖZEL kapak
- Kare yakalama değil; eski marka kartı: `python toolkit/biliyor/story/story.py --kapak OUT.jpg "Soru?" "emoji" --etiket "ÜST ETİKET"`
  (navy çizgili zemin, logo, sarı etiket, emoji, soru, "Cevabı videoda 👀" hapı). Etiket: seri için "SIRA DIŞI YERLER #N",
  gündem için kısa olay ("MALATYA 4,7 İLE SALLANDI"). Fontta "·" yok, kullanma.
- Instagram'da planlı Reel'in kapağı sonradan değiştirilemiyor: kapağı planlarken yükle (gerekirse yeniden planla, eskisini sil).

## Animasyon + stok karışık kurgu (16 Ara, kullanıcı isteği)
- Kullanıcı referansı: düz vektör, koyu lacivert zemin. Palet: zemin #0f1424, turuncu #d58a4f, krem #f3ead8, gri #8b93a8.
  Font: BricolageGrotesque-Bold + Lora-Bold.
- Her animasyon sahnesi ayrı HyperFrames projesi: `~/work/anim/<sahne>/index.html` (GSAP, `window.__timelines["main"]`),
  `hf.ps1 <sahne> check|snapshot <saniyeler>|render` → `out.mp4`. SVG gruplarında ölçek için `svgOrigin` kullan.
- sira.py spec'inde animasyon klibini `zoom: [0.863, 0.885]` ile koy (Clip 1.16 kaplama yapar; 0.863 = tam kare,
  0.862 altı "box offset can't be negative" hatası verir). Stok/Commons sahneleriyle dönüşümlü kullan.
- Animasyon sahnelerine `"loop": false` ekle (sira.py 17 Ara): yoksa sahne aralığı klipten uzunsa klip başa sarar.
- GSAP ile SVG `<g transform=...>` öğesine x/y/scale verme: transform'u ezer, öğe kayar. İç `<g>` ile sarmala.
- Görsel hattı (toolkit/media): `commons.py` (ara+indir, used_media atlar) → `sheet.py` (temas sayfası) →
  `hires.py` (seçileni büyük indir; 429 alırsa 1920'lik kalır) → `still.py CAND RAW c01:0.5` (dikey sabit klip, sayı = yatay odak).
  `words.py` ElevenLabs kelime zamanlarından altyazı grupları üretir. Sonraki kartta üst yazı: `"top": "BUGÜN 13:00"`.

## Video kalitesi (16 Ara, kullanıcı şikâyeti)
- 110/111'de platforma yüklenen dosya, ana çıktının (~3 Mbps) ~0,8 Mbps'e İKİNCİ KEZ sıkıştırılmış kopyasıydı →
  stok sahneler bulanık/bloklu (SSIM 0,92). Kural: platforma DAİMA ana render'ı yükle, asla yeniden sıkıştırma.
  sira.py artık crf 17 / preset medium / ses 192k. Önizleme için küçük kopya gerekirse ayrı adla yap, yüklemede kullanma.

## Yayınlama (16 Ara, kullanıcı kararı)
- Buffer KULLANILMAZ (yükleme sorunlu, kapak eklenemiyor). YouTube Studio + Meta Business Suite.
- **YouTube = kullanıcının Chrome'u (Claude in Chrome, mcp__claude-in-chrome__*), 18 Ara kararı.** Yerleşik tarayıcıda
  Google oturumu sürekli düşüyor; Chrome'da kanal hesabı kalıcı açık. Kendi sekmeni aç, işin bitince kapat.
  Chrome da UTC: saat alanına UTC yaz (saat dilimi menüsünde İstanbul yok). Chrome çerçevesi 1536x674:
  takvimde 18 = (527,385), saat alanı (597,555) tıkla → ctrl+a → yaz → Enter, Planla (1188,590),
  "Anladım" (925,460). Sabit yorum görevleri de Chrome araçlarıyla yazıldı.
  Meta Business Suite yerleşik tarayıcıda çalışıyor (saat/dakika için key action, type değil).
- YouTube Studio: dosya `find type="file"` ile yüklenir; saat listesinden seçilir (yazmak çalışmaz); kapak = 1.6 sn karesi.
- Meta Business Suite: `business.facebook.com/latest/reels_composer?business_id=1195548356471176&asset_id=1386731214534780`.
  Dosya girdisi gizli: önce JS ile `HTMLInputElement.prototype.click`'i yakalayıp input'u DOM'a ekle, sonra file_upload.
  Kapak: "Küçük resim → Görsel yükle". DİKKAT: tarayıcı saat dilimi UTC; TR saatinden 3 çıkar (21:30 → 18:30, 12:30 → 09:30).
- 13–14 Ara video yapılmadı (kullanıcı yoktu). 108: FB 3-1 TS seri bitti (foto konsepti, YT yIk4-JU6PAU, 15 Ara 21:30).
- **Plan (16 Ara kullanıcı kararı): günde 4 video — 10:00, 13:00, 19:00, 23:00 (TR)** = UTC 07:00, 10:00,
  16:00, 20:00. (Eski düzen 12:30/21:30 bitti; 16 Ara'da deprem 19:45, Göbeklitepe 22:00'ye çekildi.)
  Instagram planlı Reel'in saati "⋯ → Gönderiyi yönet → Gönderiyi Yeniden Planla" ile değişir; saat/dakika
  spinbutton'larına yazma çalışmaz, ok tuşlarıyla (Up/Down) ayarla. Her videoda iki seçenekli yorum CTA'sı,
  "Kaydet" + "arkadaşına gönder", sonunda "YARIN · BÖLÜM N" kartı (`next` overlay), sol üstte
  `badge: "BÖLÜM N"`. YouTube'da her videoya soru içeren yorum yaz ve sabitle.
- Örnek spec'ler: `r/specs_sira/spec98|99|100.json` (+ words.json'lar).
- Overlay türleri: bars (puan durumu çubukları), thermo (termometre), columns (sütun devrilmesi + su), hook, depth, counter(pre/suf), dots, route, mars, curve (ışık eğrisi), sizes (boyut karşılaştırma), cta(t1), next. Spec'te `badge` ("BÖLÜM N"/"GÜNDEM") ve `note` ("Temsili görseller") alanları var.
- Render: `python3 /home/claude/biliyor/bdo/sira.py spec.json ses.wav out.mp4`
  Yerleşik tarayıcı file_upload sınırı artık 10 MB (eski 3.8 MB sınırı ve 850k sıkıştırma KALDIRILDI — kaliteyi bozuyordu).
  Ana render ≤9,5 MB ise olduğu gibi yükle; büyükse TEK geçişte ana kaynaktan 2-pass x264 `-preset slow`,
  hedef bitrate = 9,5 MB×8 / süre (ses 160k). Kapak: story.py ile özel kart (yukarıya bak).
- Kare kontrolü: birkaç kareyi tile=4x2 ile birleştirip bak.

## ElevenLabs
- Ses: W3uaElFBxHYNIC54Z4ty (Enes), model eleven_v4, prompt "[excited] " ile başlar, generations_count 1.
- Flow: 9PVTj9jT8fI5slRK1SXu. creative_get_flow_run_status → media[].url (curl ile indir) + `words`
  (kelime zamanları; sayıları rakamla yazıp words.json yap: [["kelime",start,end],...]).
- mp3 → wav: `-ar 44100 -ac 1`. Aylık 40.000 kredi, video başı ~400.

## Stok görüntü kaynakları
- Sadece ücretsiz ve lisansı temiz kaynaklar: Pexels (ana), Pixabay, Mixkit (yalnız "Free License" olanlar), Coverr; uzay için NASA.
- Videvo/Videezy (atıf zorunlu) ve üçüncü taraf "ucuz indirme" servisleri (ör. gethinh) KULLANILMAZ — lisans kullanıcıya geçmiyor.
- Kullanıcı ileride kendi Envato Elements aboneliğini alabilir; alırsa her indirme "Bilmesek De Olur – Video N" projesine lisanslanır.

## Drive / Envato
- Kullanıcı Envato Elements'ten indirdiği klipleri Google Drive 'SocialProject' klasörüne (id 1eLi95o1frOf3zSySZ0AxBu8J22jn6ebj) atar; Drive bağlantısıyla çekilir. Envato'da yeterli klip yoksa Pexels.
- Commons görselleri: en.wikipedia.org sekmesinde commons API (origin=*) + upload.wikimedia thumb fetch → blob indir (CORS açık).
- PC Chrome'da pexels.com'dan ikinci blob indirmesi sessizce engelleniyor: dosya URL'sine (videos.pexels.com/video-files/...) doğrudan navigate et, doğrudan İndirilenler'e iner.

## Pexels paketi (EC2 Chrome, pexels.com sekmesinde JS)
- Arama sayfası: `/tr-tr/search/videos/<q>/?orientation=portrait`, slug regex `/video/[a-z0-9-]+-\d+/`,
  dosya regex `https://videos.pexels.com/video-files/<id>/...mp4`. 540_960/720_1280 seç, HEAD ile
  ≤3.6 MB olanı al. **fetch'te `{cache:'no-store', credentials:'omit'}` kullan** (yoksa takılıyor).
- Paket: 8 bayt big-endian uzunluk + JSON manifest + baytlar → `pexels_packN.mp4` indir
  (son: pack13). İlerleme `window.PS`, hata `window.PE`.
- Stage: device_stage_files (Downloads) → `python3 -I /home/claude/unpack9.py pack outdir/raw`.
- Klipleri thumbnail sheet ile gözden geçir; yüz odaklı/alkol/sigara olanları atla.

## Meta Business Suite (Instagram Reels planlama)
- Composer: business.facebook.com/latest/reels_composer?asset_id=1386731214534780&business_id=1195548356471176
- HTMLInputElement.prototype.click patch'i ile file input yakala (id `captured-file-input-<tag>`),
  "Video Ekle" → file_upload → 9 sn bekle.
- Açıklama **paste event** ile: `window.__cap(t)` (DataTransfer + ClipboardEvent 'paste'),
  sonuna boşluk koy, blur. (insertText paragrafları bozar.)
- Kapak: `__tag='img'`, "Görsel yükle" butonu (role=button) sonra "Görsel yükle" linki (role=link)
  → file_upload. Buton geç gelebilir, 5 sn bekleyip tekrar dene.
- "İleri" ×2 → "Planla" seçeneği → saat (618,342) / dakika (641,342) tıkla-yaz (UTC!) → alt
  "Planla" (1358,657). Doğrula: scheduled_posts sayfasında `[role=row]`.

## YouTube Studio (Shorts planlama)
- studio.youtube.com/channel/UCmWGNDptghufq1_d7GUMwow/videos/short?d=ud → "hidden file input"
  → file_upload → 5 sn → `__setTB(0,başlık)`, `__setTB(1,açıklama)` (execCommand insertText),
  `[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]` tıkla → küçük resim inputuna kapak yükle.
- JS: #next-button ×3 → #second-container-expand-button → #datepicker-trigger → scrollIntoView.
- Takvimde günü tıkla (bugün satırı y≈349), saat alanı (595,382) triple_click → "HH:MM" → Enter
  → Planla (1188,612) → "Anladım" → "Video planlandı" metnini ve shorts linkini doğrula.
- Sabit yorum: watch?v=ID → #simplebox-placeholder → #contenteditable-root insertText → #submit-button
  → yorumun ⋮ menüsü → "Sabitle" → onay "Sabitle" → "tarafından sabitlendi" metniyle doğrula.

## Kayıtlar
- `r/ab_test_7ara|8ara|9ara.json` — yayın kayıtları (A/B: foto=A, kinetic=B, genz=C, anim=D, sıra dışı=E).
- Son yayınlar: 98 Derinkuyu (YT rLeUWhO4DKY, ~1.035 izlenme ilk 13 saat), 99 Kekova (YT iPcj5EEM7Qc,
  ~1.010), 100 Salda (YT _4UYZexTvV0, IG 10 Ara 12:30), 101 James Webb ay adayı (gündem; YT i_hB2zdMp3E, IG+YT 10 Ara 21:30), 102 Pamukkale (pC0X6IF-GR0), 103 Trabzonspor (5MYH7nM-qG8), 104 Nemrut (9vFxW1B9lDw), 105 FB–TS derbi (foto konsepti, YT CtAD-4FQuk8, 12 Ara 21:30; ilk sürüm bYxF5YVyrY0 gizlide, IG'deki ilk sürüm taslaklarda).
- EC2 YouTube Studio'da planlarken saat dilimi menüsünden (GMT+03:00) seç ya da UTC saat gir; saat kutusuna JS ile focus verip yaz. Pazar günleri haftalık performans raporu sözü verildi.
- Takipçi planı (kullanıcı onayladı): seri + "Yarın:" kapanışı + sabit saatler + profil kapakları
  (`r/kapaklar/`). Bio önerisi kullanıcıya verildi; öne çıkanları kullanıcı uygulamadan ekleyecek.
