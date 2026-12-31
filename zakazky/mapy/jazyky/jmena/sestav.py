"""Z wikidata.json, CLDR a Natural Earth složí jména/<jazyk>.json (jen doložená). python3 -X utf8 -I sestav.py
Pořadí: země CLDR 49 (krátká podoba), řeky, ostrovy a města štítek Wikidat, pak náhradní zdroj (jiny-zdroj.json), nad tím rucne.json. Co nemá žádný zdroj, je v chybi.json, nic se nedomýšlí."""
import json, os, re, glob, subprocess, unicodedata
T = os.path.dirname(os.path.abspath(__file__)); K = os.path.expanduser("~/kod/"); cti = lambda f: json.load(open(f, encoding="utf-8"))
L = "uk ms ro el hu sv pt-PT he da fi nb sk hr sl nl zh-Hant ru ca sr az bg sq ka bs lt hy mk lv et is gl bn fil sw am my zh-Hans ta uz fa kk km si ky lo mn af zu eu rm ga".split()
NE = dict(uk="UK", el="EL", hu="HU", sv="SV", he="HE", bn="BN", fa="FA", ru="RU")
PISMO = dict(uk="CYRILLIC", ru="CYRILLIC", sr="CYRILLIC", bg="CYRILLIC", mk="CYRILLIC", kk="CYRILLIC", ky="CYRILLIC", mn="CYRILLIC", el="GREEK", he="HEBREW", ka="GEORGIAN", hy="ARMENIAN", bn="BENGALI", am="ETHIOPIC", my="MYANMAR", ta="TAMIL", fa="ARABIC", km="KHMER", si="SINHALA", lo="LAO")
KLICE = {"pt-PT": ["pt"], "nb": ["nb", "no"], "fil": ["fil", "tl"], "sr": ["sr-ec", "sr"], "kk": ["kk-cyrl", "kk"]}; WIKI = {"pt-PT": "pt", "nb": "no", "fil": "tl"}
P, W = cti(T + "/polozky.json"), cti(T + "/wikidata.json")["polozky"]; de = cti(K + "mapy/data/jazyky/de.json")
OSTROVY = {k[6:] for k in P if k.startswith("tvary/")} & {"fidzi", "novyzelandseverni", "tasmanie"}
iso = {}
for f in [K + "mapy/data/obsah.json", *sorted(glob.glob(K + "mapy/data/*/obsah.json"))]:
    d = cti(f); d = d.get("tvary", d)
    for k, o in d.items():
        if isinstance(o, dict) and isinstance(o.get("zeme"), list) and len(o["zeme"]) == 1 and o.get("vrstva") != "reky" and k not in OSTROVY: iso[k] = o["zeme"][0]
for k, o in cti(K + "mapy/data/ostrovy/skladba.json")["staty"].items(): iso[k] = o["zeme"]
C = json.loads(subprocess.run(["node", T + "/cldr.cjs", " ".join(L)], input=json.dumps(iso), capture_output=True, text=True, check=True).stdout)
ne = {}
for x in cti(K + "ne-data/ne_10m_populated_places.geojson")["features"]: q = x["properties"].get("WIKIDATAID"); q and ne.setdefault(q, x["properties"])
bez = lambda s: re.sub(r"\s*[\(（].*?[\)）]", "", s).split(",")[0].strip()
def pismo(l, s): return all(PISMO.get(l, "LATIN") in unicodedata.name(c, "") or l not in PISMO and "MODIFIER" in unicodedata.name(c, "") for c in s if c.isalpha())
RUCNE = cti(T + "/rucne.json")
vse, chybi, rozd = {}, {}, []; jiny = {}
if __name__ == "__main__":
    os.makedirs(T + "/jmena", exist_ok=True)
    for l in L:
        if l in ("nl", "zh-Hant", "ru", "zh-Hans"): continue   # hra je má od Výzkumu
        o = {"tvary": {}, "mesta": {}}; ch = []
        for k in [*("tvary/" + k for k in de["tvary"]), *("mesta/" + k for k in de["mesta"])]:
            odd, kl = k.split("/", 1); v = None
            if odd == "tvary" and kl in iso: v = C[l][kl]
            else:
                x = W[P[k]]; v = next((x["l"][j] for j in KLICE.get(l, [l]) if j in x["l"]), None); cl = x["w"].get(WIKI.get(l, l)); v = v and bez(v)
                if v and not pismo(l, v): ch.append((k, "štítek jiným písmem: " + v)); v = None; 
                n = ne.get(P[k], {}).get("NAME_" + NE[l]) if l in NE else None
                if v and cl and bez(cl).lower() != v.lower(): rozd.append((l, k, v, bez(cl), n or ""))
                elif v and not cl and n and bez(n).lower() != v.lower(): rozd.append((l, k, v, "", n))
                if not v:   # náhradní zdroje, každý zapsaný v jiny-zdroj.json; nic z hlavy
                    m = x["l"].get("mul") if l not in PISMO else None
                    v, z = next(((bez(s), z) for s, z in ((m, "Wikidata, společné jméno (mul)"), (cl, "název článku"), (n, "Natural Earth")) if s and pismo(l, bez(s))), (None, None))
                    if v: jiny.setdefault(l, {})[k] = [v, z]
                    elif k not in [a for a, _ in ch]: ch.append((k, "nemá Wikidata, článek ani Natural Earth"))
                    if v: ch = [c for c in ch if c[0] != k]
            if v and odd == "mesta":   # přívěsek „obec“ k městu nepatří
                w = re.sub(r"^(?:Municipio de|Kota|Orașul|Comuna) (?!Bharu|Kinabalu)| (?:kommune?|Kommune|vald|Municipality)$", "", v, flags=re.I)
                if w != v and re.search(r"kommun$", v) and w.endswith("s"): w = w[:-1]   # sv: Stavangers kommun
                if w != v and l == "et" and w.endswith("i"): w = w[:-1]   # et: Hamari vald
                v = w
                if l not in ("az", "tr") and (k.split("/")[1] in ("moldavsko", "rumunsko") or v == "Pogradeţ"): v = v.translate(str.maketrans("ţşŢŞ", "țșȚȘ"))
            if k in RUCNE.get(l, {}): v = RUCNE[l][k][0]; ch = [c for c in ch if c[0] != k]
            if v: o[odd][kl] = v
            elif odd == "tvary" and kl in iso: ch.append((k, "CLDR nemá"))
        json.dump(o, open(f"{T}/jmena/{l}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); vse[l] = o; chybi[l] = dict(ch)
        st = {}
        for m, v in o["mesta"].items(): st.setdefault((m.split("/")[0], v), []).append(m)
        d = [v for v in st.values() if len(v) > 1]
        print(l, "tvary", len(o["tvary"]), "města", len(o["mesta"]), "chybí", len(ch), "rozdíl", sum(r[0] == l for r in rozd), "dvojí", d or "")
    json.dump(jiny, open(T + "/jiny-zdroj.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); json.dump(chybi, open(T + "/chybi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); json.dump(rozd, open(T + "/rozdily.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
