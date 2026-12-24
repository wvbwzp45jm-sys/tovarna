"""Složí týdenní horoskop a změří, jak brzy se věty opakují. python3 sloz.py [cs|en]  Výběr je určený jen datem a znamením, nic se neukládá na server."""
import json, sys
from vety import *
from karty import CS as KCS, EN as KEN
T = json.load(open("polohy-104.json")); V = {"cs": CS, "en": EN}
ODSTUP = 8    # týdnů, než se smí věta vrátit; když to splní jen jedna planeta, je horoskop o větu kratší
def vzt(a, b): d = (a - b) % 12; return min(d, 12 - d)
def rada(znak):
    """Pro znamení 0–11 vrátí týdny: jedna nebo dvě planety s větou, která odpočívala nejdéle, a věta o Měsíci."""
    posl, plan, mes, o = {}, {}, {}, []
    for w, t in enumerate(T):
        k = []
        for i, p in enumerate(CS):
            z = t["z"][p]
            if z is None: continue
            d = vzt(z, znak)
            var = min((0, 1), key=lambda v: (posl.get((p, d, v), -999), v))
            k.append((posl.get((p, d, var), -999), plan.get(p, -999), (i + znak) % 6, p, d, var, z))
        k.sort(); vyb = [x for x in k if w - x[0] >= ODSTUP][:2] or k[:1]
        for _, _, _, p, d, var, _ in vyb: posl[p, d, var] = w; plan[p] = w
        m = mes.get(t["mesic"], znak); mes[t["mesic"]] = m + 1
        o.append(dict(od=t["od"], planety=[x[3:] for x in vyb], pauza=[w - x[0] for x in vyb if x[0] > -999], mesic=(t["mesic"], m % 4)))
    return o
def text(tyden, j):
    r = []
    for p, d, var, z in tyden["planety"]:
        s = POLOHA[j]["0" if d == 0 else "jinak"].format(planeta=PLANETY[j][p], ve_znameni=VE[j][z], vzt=VZT[j][d]); r.append(s + " " + V[j][p][d][var])
    return r + [MESIC[j][tyden["mesic"][0]][tyden["mesic"][1]]]
if __name__ == "__main__":
    j = sys.argv[1] if len(sys.argv) > 1 else "cs"; A = {z: rada(z) for z in range(12)}
    for z in range(12):
        p = [x for t in A[z] for x in t["pauza"]]; r1 = [x for t in A[z][:52] for x in t["pauza"]]
        print(KCS[z][0], "nejkratší pauza", min(p), "týdnů; opakovaných vět 1. rok", len(r1), "z 104, oba roky", len(p), "z 208; týdnů s míň než 2 planetami", sum(len(t["planety"]) < 2 for t in A[z]))
    allp = sorted(x for z in A for t in A[z] for x in t["pauza"]); print("pauza: nejmenší, desetina, medián", allp[0], allp[len(allp)//10], allp[len(allp)//2])
    for z in (1, 7):
        for w in (0, 1): print("\n" + (KCS if j == "cs" else KEN)[z][0], A[z][w]["od"]); print("\n".join(text(A[z][w], j)))
