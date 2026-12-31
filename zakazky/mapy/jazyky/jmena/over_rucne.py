"""Ověří jména „z vlastní znalosti“ v rucne.json proti už staženým datům (wikidata.json, stejné místo v jiných jazycích). Nic nestahuje.
stejné: jméno je i štítkem nebo názvem článku v tomhle jazyce; příbuzný: shoduje se s blízkým jazykem; místní/anglicky: neskloněný tvar latinkou, který mají i jiné jazyky; nic: jen vlastní znalost.
python3 -I over_rucne.py [vypis]"""
import collections, json, pathlib, sys
Z = pathlib.Path(__file__).resolve().parent
cti = lambda f: json.loads((Z / f).read_text(encoding="utf-8"))
R, W, P = cti("rucne.json"), cti("wikidata.json")["polozky"], cti("polozky.json")
JAZYKY = "sv da nb fi hu ro pt-PT hr sl ms".split()
VLASTNI = {"pt-PT": ("pt-pt", "pt"), "nb": ("nb", "no")}
PRIBUZNE = {"sv": ("nb", "no", "da"), "da": ("nb", "no", "sv"), "nb": ("da", "sv", "nn"), "fi": ("et", "sv"), "hu": ("sk", "de"), "ro": ("it", "fr", "es"), "pt-PT": ("gl", "es"),
            "hr": ("bs", "sl", "sh"), "sl": ("hr", "bs", "sh"), "ms": ("id",)}
def tvary(w):
    v = collections.defaultdict(set)
    for zdroj in ("l", "w"):
        for j, x in (w.get(zdroj) or {}).items():
            v[x.split(" (")[0].split(",")[0].strip()].add(j.lower())
    return v
def over():
    ven = {}
    for j in JAZYKY:
        for k, (jm, duvod) in R[j].items():
            if "vlastní znalosti" not in duvod: continue
            q = P.get(k); w = W.get(q, {}) if isinstance(q, str) else {}
            kdo = tvary(w).get(jm, set()); en = (w.get("l") or {}).get("en")
            if kdo & set(VLASTNI.get(j, (j.lower(),))): druh = "stejné"
            elif kdo & set(PRIBUZNE[j]): druh = "příbuzný"
            elif jm == en: druh = "anglicky"
            elif kdo: druh = "jiný jazyk"
            else: druh = "nic"
            ven[j, k] = (jm, druh, sorted(kdo), en, duvod)
    return ven
if __name__ == "__main__":
    V = over(); druhy = "stejné příbuzný anglicky jiný nic".split(); 
    for j in JAZYKY:
        c = collections.Counter(v[1].split()[0] for (a, _), v in V.items() if a == j); print(j, sum(c.values()), {d: c[d] for d in druhy if c[d]})
    if len(sys.argv) > 1:
        for (j, k), v in V.items():
            if v[1] in ("nic", "jiný jazyk"): print(j, k, v[0], "| en", v[3], "|", " ".join(v[2])[:40], "|", {x: (W.get(P.get(k), {}).get("l") or {}).get(x) for x in PRIBUZNE[j][:2]})
