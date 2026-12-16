"""Seçilen Commons görsellerini dikey kadraj için yüksek çözünürlükte yeniden indirir.
python hires.py CANDDIR c01 c05 ...   (3840 px standart küçük resim; orijinal küçükse orijinal)
"""
import json, os, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "bdo-video-tool/1.0 (educational shorts; commons attribution in description)"}
d, ids = sys.argv[1], sys.argv[2:]
m = {e["id"]: e for e in json.load(open(os.path.join(d, "map.json"), encoding="utf-8-sig"))}
for i in ids:
    e = m[i]
    need = 3840 if e["w"] >= e["h"] else 1920
    q = {"action": "query", "titles": e["title"], "prop": "imageinfo", "iiprop": "url|size", "format": "json"}
    if e["w"] > need:
        q["iiurlwidth"] = need
    for k in range(4):
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q), headers=UA), timeout=40))
            ii = list(j["query"]["pages"].values())[0]["imageinfo"][0]
            url = ii.get("thumburl") or ii["url"]
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
            open(os.path.join(d, i + ".jpg"), "wb").write(data)
            print(i, len(data) // 1024, "KB", url.rsplit("/", 1)[-1][:40])
            break
        except Exception as ex:
            print("  tekrar", i, ex); time.sleep(5 + 5 * k)
    time.sleep(3)
