"""vety.py + karty.py -> cs.json, en.json; kontrola úplnosti a zakázaných témat."""
import json, re
from vety import *
import karty as K
ZAK = dict(cs=r"zdrav|nemoc|peníz|peněz|výděl|smrt|osud|těhot|stane se|čeká tě|určitě|varov|nebezpe|neštěst", en=r"\bhealth|\bill\b|\bmoney|\bdeath|\bfate|pregnan|will happen|awaits|\bdanger|\bwarn")
def out(j):
    V, KA = {"cs": (CS, K.CS), "en": (EN, K.EN)}[j]; dat = K.en_datum if j == "en" else str
    return dict(otazka=K.OTAZKA[j], znameni=[dict(id=z, nazev=KA[i][0], tradice=KA[i][1], slunce_znameni=dat(K.ZNAM[i]), slunce_souhvezdi=dat(K.SOUH[i])) for i, z in enumerate(K.Z)],
        rozdil=K.ROZDIL[j], hranice=K.NEVI[j], poloha=POLOHA[j], planety=PLANETY[j], ve_znameni=VE[j], vzdalenost=VZT[j], vety=V, mesic=MESIC[j], souhvezdi=SOUHVEZDI[j])
def texty(x): return [x] if isinstance(x, str) else [t for y in (x.values() if isinstance(x, dict) else x) for t in texty(y)]
def tvar(x): return None if isinstance(x, str) else {k if not k in CS else k: tvar(v) for k, v in x.items()} if isinstance(x, dict) else [tvar(v) for v in x]
O = {j: out(j) for j in ("cs", "en")}; assert tvar(O["cs"]) == tvar(O["en"]), "jazyky nemají stejnou stavbu"
for j, o in O.items():
    t = texty(o); v = texty(o["vety"]); assert len(set(v)) == 84, "opakovaná věta"; spatne = [x for x in t if re.search(ZAK[j], x, re.I)]; assert not spatne, spatne
    json.dump(o, open(j + ".json", "w"), ensure_ascii=False, indent=1); print(j, "vět o planetách", len(v), "textů celkem", len(t))
