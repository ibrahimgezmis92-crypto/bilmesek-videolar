"""Wikimedia Commons'tan lisansı temiz fotoğrafları indirir.

Kullanım:
  python -I -X utf8 commons.py OUTDIR "arama 1" "arama 2" ... [--n 12] [--minw 1600]

OUTDIR/cNN.jpg + OUTDIR/map.json (id, title, lic, art, w, h, url) yazar.
Sadece CC BY / CC BY-SA / CC0 / Public domain kabul edilir. used_media.json'daki başlıklar atlanır.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "bdo-video-tool/1.0 (educational shorts; commons attribution in description)"}
API = "https://commons.wikimedia.org/w/api.php"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USED = os.path.join(ROOT, "r", "used_media.json")
OK_LIC = re.compile(r"^(CC BY(-SA)? [1-4]\.0|CC0|Public domain|PD)", re.I)


def get(params):
    params = dict(params, format="json")
    for i in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA), timeout=40)
            j = json.load(r)
            if "error" not in j:
                return j
        except Exception as e:  # geçici ağ hatası
            print("  tekrar:", e)
        time.sleep(2 + i * 3)
    return {}


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def main():
    a = sys.argv[1:]
    n, minw = 12, 1600
    if "--n" in a:
        i = a.index("--n"); n = int(a[i + 1]); del a[i:i + 2]
    if "--minw" in a:
        i = a.index("--minw"); minw = int(a[i + 1]); del a[i:i + 2]
    out, queries = a[0], a[1:]
    os.makedirs(out, exist_ok=True)
    used = set()
    if os.path.exists(USED):
        used = {e.get("title") for e in json.load(open(USED, encoding="utf-8")).get("commons", [])}
    mp = os.path.join(out, "map.json")
    res = json.load(open(mp, encoding="utf-8-sig")) if os.path.exists(mp) else []
    seen = {e["title"] for e in res} | used
    for q in queries:
        j = get({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
                 "gsrlimit": 40, "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920})
        pages = sorted(j.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
        got = 0
        for p in pages:
            if got >= n:
                break
            t = p["title"]
            if t in seen or not p.get("imageinfo"):
                continue
            ii = p["imageinfo"][0]
            if ii.get("mime") != "image/jpeg" or ii["width"] < minw:
                continue
            md = ii.get("extmetadata", {})
            lic = strip(md.get("LicenseShortName", {}).get("value"))
            if not OK_LIC.match(lic):
                continue
            art = strip(md.get("Artist", {}).get("value")) or "Bilinmiyor"
            art = re.sub(r"\s+", " ", art)[:80]
            cid = "c%02d" % (len(res) + 1)
            url = ii.get("thumburl") or ii["url"]
            try:
                data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
            except Exception as e:
                print("  indirilemedi", t, e); continue
            open(os.path.join(out, cid + ".jpg"), "wb").write(data)
            res.append({"id": cid, "title": t, "lic": lic, "art": art, "w": ii["width"], "h": ii["height"], "q": q})
            seen.add(t); got += 1
            print(cid, lic, "|", art, "|", t[5:90])
            time.sleep(2.5)
    json.dump(res, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
