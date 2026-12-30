"""Jména (jen štítky a názvy článků, CC0) míst z Mapema z Wikidat pro nové jazyky. Povolil Vojta 30. 12. 2026 (přes Minii). python3 -I stahni.py → polozky.json, wikidata.json
Po 50 položkách, mezi dotazy 2 s. Hotové znovu nestahuje."""
import json, os, re, time, unicodedata, urllib.parse, urllib.request, glob, datetime
T = os.path.dirname(os.path.abspath(__file__)); K = os.path.expanduser("~/kod/"); V = K + "vyzkum/prilezitosti/slepe-mapy/jmena/"
cti = lambda f: json.load(open(f, encoding="utf-8"))
SKUPINY = ["en mul uk ms ro el hu sv pt nb he da fi sk hr sl ru ca sr sr-ec sr-el az bg sq ka bs lt hy mk lv et is gl no".split(),
           "en mul bn fil tl sw am my ta uz fa kk kk-cyrl km si ky lo mn af zu eu rm ga nl zh-hant zh-tw zh-hans zh".split()]
WIKI = "uk ms ro el hu sv pt no he da fi sk hr sl ru ca sr az bg sq ka bs lt hy mk lv et is gl bn tl sw am my ta uz fa kk km si ky lo mn af zu eu rm ga".split()
def api(**p):
    p.update(format="json", maxlag=5)
    for i in range(5):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(p), headers={"User-Agent": "research-script/1.0"}), timeout=60))
            if "error" not in d: time.sleep(2); return d
        except OSError as e: d = e
        time.sleep(20 * (i + 1))
    raise RuntimeError(d)
slug = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower().replace("ł", "l").replace("ø", "o").replace("đ", "d").replace("ð", "d").replace("æ", "ae").replace("ı", "i")).encode("ascii", "ignore").decode())
if __name__ == "__main__":
    de = cti(K + "mapy/data/jazyky/de.json"); P = cti(V + "polozky.json"); N = cti(V + "nova-overeni.json")
    pol = {"tvary/" + k: q for k, q in P["tvary"].items()}; pol |= {"mesta/" + k: v["q"] for k, v in N.items()}
    kl = {}
    for k in de["mesta"]: z, s = k.split("/"); kl[z, re.sub(r"[^a-z0-9]", "", s)] = k
    zbyva = []
    for z, v in P["mesta"].items():
        for cs, q in v.items():
            k = kl.get((z, slug(cs)))
            if k: pol["mesta/" + k] = q
            else: zbyva.append((z, cs))
    CL = eval(re.search(r"CL=(\{.*?\})", open(V + "svet/stahni_wikipedii.py", encoding="utf-8").read(), re.S)[1], {"__builtins__": {}}) | {"negros": "Negros"}
    chybi = {k: t for k, t in CL.items() if k in de["tvary"] and "tvary/" + k not in pol}; ti = sorted(set(chybi.values()))
    r = {}
    for e in api(action="wbgetentities", sites="enwiki", titles="|".join(ti[:50]), props="sitelinks|labels", languages="en", sitefilter="enwiki")["entities"].values():
        if "sitelinks" in e: r[e["sitelinks"]["enwiki"]["title"]] = e["id"]
    for k, t in chybi.items():
        if t in r: pol["tvary/" + k] = r[t]
        else: print("bez položky", k, t)
    print("města bez klíče", zbyva, "| klíče bez položky", [k for k in de["mesta"] if "mesta/" + k not in pol])
    json.dump(dict(sorted(pol.items())), open(T + "/polozky.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    f = T + "/wikidata.json"; D = cti(f) if os.path.exists(f) else {"zdroj": "Wikidata (CC0), www.wikidata.org/w/api.php wbgetentities, štítky a názvy článků", "datum": str(datetime.date.today()), "polozky": {}}
    ids = [q for q in sorted(set(pol.values())) if q not in D["polozky"]]
    for i in range(0, len(ids), 50):
        for n, L in enumerate(SKUPINY):
            for q, e in api(action="wbgetentities", ids="|".join(ids[i:i+50]), props="labels|sitelinks|descriptions" if not n else "labels", languages="|".join(L))["entities"].items():
                x = D["polozky"].setdefault(q, {"p": "", "l": {}, "w": {}}); x["l"] |= {k: v["value"] for k, v in e.get("labels", {}).items()}
                if not n: x["p"] = e.get("descriptions", {}).get("en", {}).get("value", ""); x["w"] = {w: e["sitelinks"][w + "wiki"]["title"] for w in WIKI if w + "wiki" in e.get("sitelinks", {})}
        json.dump(D, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=0); print(i, len(D["polozky"]), flush=True)
