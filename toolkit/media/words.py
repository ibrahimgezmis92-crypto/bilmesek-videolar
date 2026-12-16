"""words_raw.json -> spec için words + groups.

Kullanım: python words.py DIR '[["on","iki,"],"12,"]' ...
Her argüman: [ardışık kelime listesi (küçük/büyük harf duyarsız), yerine yazılacak metin].
DIR/words.json ({"words":..., "groups":...}) yazar.
"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")


def low(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def merge(words, reps):
    out, i = [], 0
    while i < len(words):
        hit = False
        for seq, txt in reps:
            n = len(seq)
            if [low(w[0]) for w in words[i:i + n]] == [low(s) for s in seq]:
                out.append([txt, words[i][1], words[i + n - 1][2]]); i += n; hit = True
                break
        if not hit:
            out.append(list(words[i])); i += 1
    return out


def groups(words):
    gs, cur = [], None
    for w in words:
        if cur is None:
            cur = [w[1], w[2], 1, w[0]]
        else:
            cur[1] = w[2]; cur[2] += 1; cur[3] = w[0]
        dur = cur[1] - cur[0]
        last = w[0]
        if last[-1] in ".!?" or dur > 1.9 or (last[-1] in ",:" and dur > 0.9) or cur[2] >= 5:
            gs.append([round(cur[0], 3), round(cur[1], 3)]); cur = None
    if cur:
        gs.append([round(cur[0], 3), round(cur[1], 3)])
    return gs


if __name__ == "__main__":
    d = sys.argv[1]
    rp = os.path.join(d, "reps.json")  # PowerShell tırnakları bozduğu için dosyadan da okunur
    reps = json.load(open(rp, encoding="utf-8")) if os.path.exists(rp) else [json.loads(a) for a in sys.argv[2:]]
    w = merge(json.load(open(os.path.join(d, "words_raw.json"), encoding="utf-8")), reps)
    g = groups(w)
    json.dump({"words": w, "groups": g}, open(os.path.join(d, "words.json"), "w", encoding="utf-8"), ensure_ascii=False)
    for a, b in g:
        print(f"{a:6.2f}-{b:6.2f}", " ".join(x[0] for x in w if a <= x[1] < b + 0.001))
