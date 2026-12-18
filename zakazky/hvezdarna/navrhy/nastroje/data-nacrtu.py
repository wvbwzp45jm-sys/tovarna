"""Sestaví navrhy/spolecne/data.js pro náčrty směru ze skutečných dat Mirasky.
Scénář: Praha (pásmo 50° s.), 15. 1. 2027 21:00 (LST z data/tiery.py), 8. den hraní.
Spuštění: python3 -I navrhy/nastroje/data-nacrtu.py  (čte ~/kod/mirasky, nic nestahuje)."""
import datetime, json, math, os, sys
MIR = os.path.expanduser("~/kod/mirasky")
sys.path.insert(0, os.path.join(MIR, "data"))
import tiery  # noqa: E402

d = json.load(open(os.path.join(MIR, "data/vystup/mirasky-data.json"), encoding="utf-8"))
H = d["hvezdy"]; S = {c["id"]: c for c in d["souhvezdi"]}
PHI = 50.0; DATUM = datetime.date(2027, 1, 15); LST = tiery.lst21(DATUM)
t = tiery.prvni_spusteni(d, "Europe/Prague", DATUM)
JAZ = ("cs", "ar", "ja")

def altaz(ra, dec):
    ha = math.radians((LST - ra) * 15); de = math.radians(dec); f = math.radians(PHI)
    sa = math.sin(de) * math.sin(f) + math.cos(de) * math.cos(f) * math.cos(ha)
    alt = math.asin(sa)
    az = math.atan2(-math.sin(ha) * math.cos(de), math.cos(f) * math.sin(de) - math.sin(f) * math.cos(de) * math.cos(ha))
    return math.degrees(alt), math.degrees(az) % 360

def mapa(ra, dec):  # pohled vzhůru: sever nahoře, východ vlevo, zenit uprostřed, obzor r = 1
    alt, az = altaz(ra, dec); r = (90 - alt) / 90; a = math.radians(az)
    return round(-math.sin(a) * r, 4), round(-math.cos(a) * r, 4), alt

hotove = t["tiery"][0][:7] + ["Cnc"]      # 8. den: 7 z tieru 1 + Rak z tieru 2
souhv = []
for c in d["souhvezdi"]:
    tier = next(i + 1 for i, s in enumerate(t["tiery"]) if c["id"] in s)
    cary = []
    for cara in c["cary"]:
        cary.append([list(mapa(H["ra"][c["hv"][i]], H["dec"][c["hv"][i]])[:2]) + [round(mapa(H["ra"][c["hv"][i]], H["dec"][c["hv"][i]])[2])] for i in cara])
    stred = mapa(c["ra"], c["dec"])
    if stred[2] < -10 and all(p[2] < 0 for cr in cary for p in cr):
        continue
    souhv.append({"id": c["id"], "jm": {j: c["jm"][j] for j in JAZ}, "tier": tier, "hotovo": c["id"] in hotove,
                  "stred": stred[:2], "alt": round(stred[2]), "cary": cary})

pozadi = []
for i in range(len(H["hr"])):
    m = H["mag"][i]
    if m is None or m > 5.0: continue
    x, y, alt = mapa(H["ra"][i], H["dec"][i])
    if alt > 0: pozadi.append([x, y, m, H["bv"][i]])

o = S["Ori"]; kus = o["cary"][0][:7]
orion = {"jm": {j: o["jm"][j] for j in JAZ}, "kus": [[o["xy"][i][0], o["xy"][i][1], H["mag"][o["hv"][i]], H["bv"][o["hv"][i]], d["jmenaHvezd"].get(str(o["hv"][i]))] for i in kus],
         "cele": [[o["xy"][i] for i in cara] for cara in o["cary"]]}

def lokalne(ra0, dec0, ra, dec, mer):  # gnómonická projekce kolem středu, stupně → jednotky
    a0, d0, a, de = map(math.radians, (ra0 * 15, dec0, ra * 15, dec))
    cc = math.sin(d0) * math.sin(de) + math.cos(d0) * math.cos(de) * math.cos(a - a0)
    x = math.cos(de) * math.sin(a - a0) / cc; y = (math.cos(d0) * math.sin(de) - math.sin(d0) * math.cos(de) * math.cos(a - a0)) / cc
    return round(-math.degrees(x) * mer, 2), round(-math.degrees(y) * mer, 2)


# Skutečné hvězdy kolem kousku Orionu ve stejné projekci jako xy (lineární fit gnómonické projekce na xy z dat)
def fit_okoli(c, polomer=1.9):
    hv = c["hv"]; pts = [lokalne(c["ra"], c["dec"], H["ra"][i], H["dec"][i], 1) for i in hv]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; X = [q[0] for q in c["xy"]]; Y = [q[1] for q in c["xy"]]
    def lin(a, b):
        n = len(a); ma = sum(a) / n; mb = sum(b) / n
        k = sum((u - ma) * (v - mb) for u, v in zip(a, b)) / sum((u - ma) ** 2 for u in a); return k, mb - k * ma
    kx, qx = lin(xs, X); ky, qy = lin(ys, Y)
    chyba = max(abs(kx * p[0] + qx - x) + abs(ky * p[1] + qy - y) for p, x, y in zip(pts, X, Y))
    sx = max(xs) - min(xs); sy = max(ys) - min(ys); out = []; car = set(hv[i] for i in kus)
    for i in range(len(H["hr"])):
        if i in car or H["mag"][i] is None: continue
        if abs(H["dec"][i] - c["dec"]) > 35: continue
        p = lokalne(c["ra"], c["dec"], H["ra"][i], H["dec"][i], 1)
        if min(xs) - polomer * sx < p[0] < max(xs) + polomer * sx and min(ys) - polomer * sy < p[1] < max(ys) + polomer * sy:
            out.append([round(kx * p[0] + qx), round(ky * p[1] + qy), H["mag"][i], H["bv"][i]])
    return out, round(chyba, 1)
orion_okoli, orion_chyba = fit_okoli(o)
orion["okoli"] = orion_okoli
print("Orion okolí:", len(orion_okoli), "hvězd, chyba fitu", orion_chyba, "jednotek z 1000")

m45 = next(m for m in d["mlhoviny"] if m["id"] == "M 45")
plejady = []
for i in range(len(H["hr"])):
    if H["mag"][i] is None: continue
    if abs(H["dec"][i] - m45["dec"]) < 1.2 and abs(H["ra"][i] - m45["ra"]) * 15 * math.cos(math.radians(24)) < 1.4:
        x, y = lokalne(m45["ra"], m45["dec"], H["ra"][i], H["dec"][i], 1)
        plejady.append([x, y, H["mag"][i], H["bv"][i], d["jmenaHvezd"].get(str(i))])
mlhovina = {"id": "M 45", "jm": {j: m45["jm"][j] for j in JAZ}, "con": {j: S["Tau"]["jm"][j] for j in JAZ}, "hvezdy": plejady}

pol = []
for i in range(len(H["hr"])):
    m = H["mag"][i]
    if m is None or m > 4.6 or H["dec"][i] < 55: continue
    r = 90 - H["dec"][i]; a = math.radians(H["ra"][i] * 15 - LST * 15)
    pol.append([round(-math.sin(a) * r, 2), round(-math.cos(a) * r, 2), m, H["bv"][i], d["jmenaHvezd"].get(str(i))])

tiery_out = [{"nazev": n, "ids": ids, "jm": [S[i]["jm"]["cs"] for i in ids], "hotovo": sum(1 for i in ids if i in hotove)} for n, ids in zip(t["nazvy"], t["tiery"])]
out = {"scenar": "Praha, pásmo 50° s., 15. 1. 2027 21:00, 8. den", "lst": round(LST, 3), "souhvezdi": souhv, "pozadi": pozadi,
       "orion": orion, "mlhovina": mlhovina, "pol": pol, "tiery": tiery_out}
out["orion"] = orion
cil = os.path.join(os.path.dirname(__file__), "..", "spolecne", "data.js")
with open(cil, "w", encoding="utf-8") as f:
    f.write("/* Vygenerováno nastroje/data-nacrtu.py ze ~/kod/mirasky (Wikidata CC0, ConstellationLines CC BY 4.0, IAU WGSN). Needitovat. */\n")
    f.write("window.MIR = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(len(souhv), "souhvězdí nad obzorem,", len(pozadi), "hvězd pozadí,", len(plejady), "Plejády,", len(pol), "u pólu;", os.path.getsize(cil), "B")
print([ (s[4], s[2]) for s in plejady if s[2] < 6])
print(orion["kus"])
