"""Složí zaznamy/*.json do MATICE.json (215 položek × hráči) a vypíše souhrn. Spuštění: python3 -I matice.py"""
import glob, json, os, re, collections
Z = os.path.dirname(os.path.abspath(__file__))
CISLA = [f"O{i:02d}" for i in range(1, 55)] + [f"F{i:02d}" for i in range(1, 108)] + [f"S{i:02d}" for i in range(1, 55)]
M = {"hraci": {}, "polozky": {c: {} for c in CISLA}}
for f in sorted(glob.glob(os.path.join(Z, "zaznamy", "*.json"))):
    d = json.load(open(f, encoding="utf-8")); h = os.path.basename(f)[:-5]
    M["hraci"][h] = {k: d.get(k) for k in ("commit", "zacatek", "konec")}
    for c in CISLA:
        x = d["polozky"].get(c) or {}
        M["polozky"][c][h] = {k: x.get(k, "chybí") for k in ("nasel", "pochopil", "dokoncil", "dukaz")}
    s = collections.Counter(M["polozky"][c][h]["dokoncil"] for c in CISLA)
    print(h, dict(s), "bez důkazu:", sum(not str(M["polozky"][c][h]["dukaz"]).strip() for c in CISLA))
json.dump(M, open(os.path.join(Z, "MATICE.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for c in CISLA:
    v = [x["dokoncil"] for x in M["polozky"][c].values()]
    if "ne" in v: print(c, v.count("ne"), "z", len(v), "ne")
