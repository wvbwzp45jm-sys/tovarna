"""Referenční výpočet pro Továrnu: cesta k pólu a prvních pět souhvězdí podle místa a data; sousedé pro Kukátko.
python3 navsteva_v5.py <výstupní složka>   → prvni-navsteva.json (13 míst × 12 měsíců), sousede.json (88 souhvězdí)"""
import sys, json, os, collections
from prvnich5 import *
import poly as PO
PRIPUSTNA = [i for i in SV if 4 <= CAR[i] <= 9]
HLAVNI, NAHRADNI, LEHKE, U_POLU = 20, 15, 25, 15
def tmave_hodiny(la, lo, tz, rok, m, d):
    """20, 21, 22 h se Sluncem aspoň 9° pod obzorem; když žádná, první tmavá celá hodina do 3:00, jinak hodina s nejnižším Sluncem."""
    o = []
    for h in (20, 21, 22, 23, 24, 25, 26, 27):
        t = PO.datetime.datetime(rok, m, d, h % 24, tzinfo=PO.ZoneInfo(tz)) + PO.datetime.timedelta(days=h // 24); n = PO.dny(t); s = PO.vys(*PO.slunce(n), la, lo, n)
        o.append((h % 24, n, s))
    a = [x for x in o[:3] if x[2] <= -9]
    if a: return a, True
    b = [x for x in o[3:] if x[2] <= -9]
    return ([b[0]], True) if b else ([min(o, key=lambda x: x[2])], False)
def navsteva(la, lo, tz, rok, m, d):
    hod, tma = tmave_hodiny(la, lo, tz, rok, m, d)
    nej = lambda body: max(min(PO.vys(ra, dc, la, lo, n) for ra, dc in body) for _, n, _ in hod)
    V = {c: nej([PO.HV[x] for x in hv]) for c, hv in PO.CESTY.items()}
    A = {i: nej([(H["ra"][k], H["dec"][k]) for k in SO[i]["hv"]]) for i in SV}
    cesta = None
    if la >= 15: cesta = "vuz" if V["Velký vůz"] >= HLAVNI else "kasiopeja" if V["Kasiopeja"] >= NAHRADNI else None
    if la <= -15: cesta = "kriz" if V["Kříž sám"] >= HLAVNI else "canopus" if V["Achernar a Canopus"] >= NAHRADNI else None
    leh = sorted((i for i in PRIPUSTNA if A[i] >= LEHKE), key=lambda i: (lehkost(i)[3] > 4.2, skore(i)))    # nejdřív ta, která jsou venku vidět i u města
    polni = {True: "UMi", False: "Hyi"}[la > 0]; ma = cesta and A[polni] >= U_POLU
    bez = leh[:5]    # pět lehkých, když se cesta k pólu nestaví
    leh = [i for i in leh if i != polni or not ma]
    vod = {"kasiopeja": "Cas", "kriz": "Cru"}.get(cesta)
    if vod in SV and A[vod] >= NAHRADNI: leh = [vod] + [i for i in leh if i != vod]    # hráč nejdřív nakreslí to, podle čeho pak hledá pól
    if cesta: s = leh[:2] + ["POL"] + ([polni] if ma else leh[2:3]) + (leh[2:3] if ma else leh[3:4])
    else: s = leh[:5]
    return dict(cesta=cesta, poradi=s, **(dict(poradi_bez_canopu=bez) if cesta == "canopus" else {}), hodina=hod[-1][0] if tma else None, tma=tma, vysky={k: round(v) for k, v in V.items()})
def sousede(nejvys=6):
    vc = {i: [PO.v3(H["ra"][k], H["dec"][k]) for k in SO[i]["hv"]] for i in SO}; o = {}
    for i in SO:
        r = sorted((min(PO.uhel(a, b) for a in vc[i] for b in vc[j]), j) for j in SO if j != i)
        r = r[:nejvys-1] + [min([x for x in r[nejvys-1:nejvys+4] if x[0] <= 25] or r[nejvys-1:nejvys], key=lambda x: min(H["mag"][k] or 9 for k in SO[x[1]]["hv"]))]    # šestý: z dalších pěti do 25° ten s nejjasnější hvězdou (u Orionu Velký pes se Siriem)
        o[i] = [dict(id=j, uhel=round(u, 1)) for u, j in r]
    return o
if __name__ == "__main__":
    kam = sys.argv[1]; T = []
    for jm, la, lo, tz in PO.MISTA:
        for m in range(1, 13): T.append(dict(misto=jm, sirka=la, delka=lo, pasmo=tz, datum=f"2027-{m:02d}-21", **navsteva(la, lo, tz, 2027, m, 21)))
    json.dump(dict(_popis="Referenční výsledky pro test hry. cesta: vuz, kasiopeja, kriz, canopus, null = pět souhvězdí. POL = krok orientace. poradi_bez_canopu = platí, dokud se cesta přes Canopus nestaví. hodina = poslední hodina, pro kterou se počítalo; null = netmí se.", pripady=T), open(kam + "/prvni-navsteva.json", "w"), ensure_ascii=False, indent=1)
    s = sousede(); json.dump(dict(_popis="Pět nejbližších souhvězdí podle nejmenšího úhlu mezi hvězdami na čarách; šesté je z dalších pěti do 25° to s nejjasnější hvězdou.", sousede=s), open(kam + "/sousede.json", "w"), ensure_ascii=False, indent=1)
    for jm, *_ in PO.MISTA: print(f"{jm:13s}", " ".join(f"{(x['cesta'] or '-')[:4]:4s}" for x in T if x["misto"] == jm))
    print(collections.Counter(len(x["poradi"]) for x in T), "míst bez tmy", [(x["misto"], x["datum"][5:7]) for x in T if not x["tma"]])
    for x in T:
        if x["datum"][5:7] in ("12",): print(x["misto"], x["cesta"], x["poradi"], x["hodina"])
    print("Orion", s["Ori"]); u = [y["uhel"] for v in s.values() for y in v]; print("šestý soused nejdál", max(u), "souhvězdí se sousedem nad 25°:", [i for i, v in s.items() if v[5]["uhel"] > 25])
