#!/usr/bin/env python3
"""Celý nový jazyk Mapema jedním číslovaným seznamem. python3 -X utf8 -I preklad.py <příkaz> <jazyk> [kořen Mapema]
  podklad  → prace/<jazyk>/zdroj-NN.tsv (číslo, druh, anglicky, česky; řádek # Jména = jména, která ve hře budou)
  kontrola → projde prace/<jazyk>/preklad-NN.tsv (číslo, překlad)
  hotovo   → jen nl a zh-Hant: co už hra přeložené má a angličtina se od té doby nezměnila, uloží do prace/<jazyk>/hotovo.json; podklad to vynechá, vloz to nechá, jak je
  vloz     → totéž a zapíše app/*-texty, app/texty, app/zasady, data/jazyky, data/karty
Stejná věta tvaru se překládá jednou. Jména jsou z jmena/jmena/<jazyk>.json, chybějící zůstanou anglicky."""
import json, os, pathlib, re, sys
T = pathlib.Path(__file__).resolve().parent; PRIKAZ, J = sys.argv[1:3]; K = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~/kod/mapy-karty-preklad"))
P = T / "prace" / J; cti = lambda p: json.loads(pathlib.Path(p).read_text(encoding="utf-8")); DAVKA = 24000
SEVER = ("sv", "da", "nb", "fi"); RIMSKE = ("ro", "pt-PT", "hu", "uk"); TIS = dict(hr=("tisuć[ae]", "."), sl=("tisoč", "."), ms=("ribu", ","), nl=("duizend", "."), sk=("tisíc", "\u00a0"), uk=("тис.", "\u00a0"), el=("χιλιάδες", "."), ro=("de mii", "."), hu=("ezer", "\u00a0"), **{"pt-PT": ("mil", "\u00a0")}, sv=("tusen", "\u00a0"), da=("tusind", "."), nb=("tusen", "\u00a0"), fi=("tuhatta", "\u00a0"))   # slovo pro tisíc a oddělovač tisíců
UI = ["texty", "karty-texty", "kout-texty", "nabidka-texty", "oslava-texty", "vyprava-texty", "zasady"]
def listy(o, c=()):
    if isinstance(o, str): yield c, o
    else:
        for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()): yield from listy(v, c + (k,))
def na(o, c):
    for k in c:
        try: o = o[k]
        except (KeyError, IndexError, TypeError): return ""
    return o if isinstance(o, str) else ""
def tvary():
    v = {}
    for p in [K / "data/obsah.json", *sorted((K / "data").glob("*/obsah.json")), *sorted((K / "data/ostrovy").glob("hra-*.json"))]:
        o = cti(p)
        for d in ([o.get("obsah", {}), o.get("staty", {})] if p.name.startswith("hra-") else [o.get("tvary", o)]):
            for k, x in d.items():
                if isinstance(x, dict) and "veta" in x and "kusy" in x: v.setdefault(k, x)
    return v
def hranice():
    v = {}
    for p in sorted((K / "data").glob("**/mapa.json")):
        for us in cti(p).get("carky", {}).values():
            for u in us: v[u["popis"]["en"]] = u["popis"]["cs"]
    return v
def karty(): return {str(p.relative_to(K / "data/karty")): cti(p) for d in ("stat", "reka", "ostrov", "mesto") for p in sorted((K / "data/karty" / d).glob("**/*.json"))}
JM = cti(T / f"jmena/jmena/{J}.json"); MESTA = {}
def slovnik(zeme):
    if zeme not in MESTA:
        en = {k.split("/", 1)[1]: v for k, v in ENM.items() if k.split("/")[0] == zeme}
        MESTA[zeme] = "; ".join(f"{en[s]} = {JM['mesta'].get(f'{zeme}/{s}', '(bez zdroje, nech anglicky)')}" for s in en)
    return MESTA[zeme]
ENM = {}
for p in (K / "data/mesta").glob("*.json"):
    if p.stem == "seznam": continue
    import unicodedata
    for m in cti(p)["mesta"]:
        s = unicodedata.normalize("NFD", m["jmeno"]["cs"].lower().replace("ł", "l").replace("ø", "o").replace("đ", "d").replace("ð", "d").replace("æ", "ae").replace("ı", "i")); ENM[f"{p.stem}/" + re.sub(r"[^a-z0-9]", "", s)] = m["jmeno"]["en"]
def jednotky():
    """[(nadpis, slovník, [(klíč, druh, en, cs)])]"""
    ven = []
    for u in UI:
        e = K / f"app/{u}/en.json"; c = cti(K / f"app/{u}/cs.json"); ven.append((f"Ovládání: app/{u}", "", [(("ui", u, *q), "ui " + ".".join(map(str, q)), s, na(c, q)) for q, s in listy(cti(e)) if s.strip()]))
    ven.append(("Poznámky ke sporným hranicím", "", [(("n", e), "poznámka", e, c) for e, c in hranice().items()])); bylo = set()
    zd = cti(T.parent / "preklad-zdroj.json")
    ven.append(("Části zemí", "", [(("casti", k, i), "část", x["en"], x["cs"]) for k, v in zd["casti"].items() for i, x in enumerate(v)]))
    for k, o in tvary().items():
        r = []
        for d, n, x in [("v", "věta", o["veta"]), *((a, b, q[c]) for q in o["kusy"] for a, b, c in (("j", "název kusu", "jmeno"), ("h", "nápověda", "pomucka")))]:
            if (d, x["en"]) not in bylo: bylo.add((d, x["en"])); r.append(((d, x["en"]), n, x["en"], x["cs"]))
        ven.append((o["jmeno"]["en"] + " = " + JM["tvary"].get(k, "?"), slovnik(k), r))
    zeme = ""
    for f, a in karty().items():
        t = a["texty"]; r = [(("k", f, *q), ".".join(map(str, q)), s, na(t["cs"], q)) for q, s in listy(t["en"]) if s.strip()]
        if (a.get("foto") or {}).get("popis", {}).get("en"): r.append((("p", f), "popis fotky", a["foto"]["popis"]["en"], a["foto"]["popis"].get("cs", "")))
        z = a.get("zeme") if a["druh"] == "mesto" else a["id"]; sl = slovnik(z) if z != zeme else ""; zeme = z
        ven.append((f"Karta {a['druh']} {a['id']}" + (f" ({JM['tvary'].get(z, z)})"), sl, r))
    r = []   # dílky samostatných částí (Severní Irsko); na konci, ať se číslování nehýbe
    for k, o in tvary().items():
        for d, n, x in ((a, b, q[c]) for part in o.get("casti") or [] for q in part["kusy"] for a, b, c in (("j", "název kusu", "jmeno"), ("h", "nápověda", "pomucka"))):
            if (d, x["en"]) not in bylo: bylo.add((d, x["en"])); r.append(((d, x["en"]), n, x["en"], x["cs"]))
    ven.append(("Dílky samostatných částí", "", r)); return ven
def hotovo():
    """Klíč → dosavadní překlad. Staré znění (nl je z 28. 12.) se pozná podle angličtiny v commitu STARY."""
    import subprocess
    STARY = "27bf3714"
    def tehdy(f):
        r = subprocess.run(["git", "-C", str(K), "show", f"{STARY}:{f}"], capture_output=True, text=True); return json.loads(r.stdout) if r.returncode == 0 else {}
    PRELOZIT = {"proc.zpameti", "tvar.rada.zpameti", "rada.nedokonceny", "rada.navUmis"}   # angličtina se změnila po překladu
    h = {}
    for u in UI:
        p = K / f"app/{u}/{J}.json"
        if not p.is_file(): continue
        x = cti(p)
        for q, s in listy(cti(K / f"app/{u}/en.json")):
            t = na(x, q)
            if not t and q[-1] in ("one", "other"):   # čínština má jen other, někde rovnou větu
                v = x
                for k in q[:-1]: v = v.get(k, {}) if isinstance(v, dict) else {}
                t = v if isinstance(v, str) else v.get("other", "") if isinstance(v, dict) else ""
            if t and ".".join(map(str, q)) not in PRELOZIT: h[("ui", u, *q)] = t
    d = cti(K / f"data/jazyky/{J}.json"); stare = {}
    for f in ["data/obsah.json", *(str(p.relative_to(K)) for p in (K / "data").glob("*/obsah.json"))]: stare.update(tehdy(f))
    for k, o in tvary().items():
        s = stare.get(k)
        if not s: continue
        if d["vety"].get(k) and s["veta"]["en"] == o["veta"]["en"]: h.setdefault(("v", o["veta"]["en"]), d["vety"][k])
        kusy, tehdejsi = d["kusy"].get(k, []), s["kusy"]
        if len(kusy) < len(o["kusy"]) or len(tehdejsi) != len(o["kusy"]): continue
        for q, t, x in zip(o["kusy"], tehdejsi, kusy):
            for a, c in (("j", "jmeno"), ("h", "pomucka")):
                if q[c]["en"] == t[c]["en"] and x[c]: h.setdefault((a, q[c]["en"]), x[c])
    for k, v in d.get("casti", {}).items():
        for i, x in enumerate(v): h["casti", k, i] = x
    P.mkdir(parents=True, exist_ok=True); (P / "hotovo.json").write_text(json.dumps([[list(k), v] for k, v in h.items()], ensure_ascii=False, indent=0) + "\n", encoding="utf-8"); print(len(h), "hotových textů")
HOT = {tuple(k): v for k, v in cti(P / "hotovo.json")} if (P / "hotovo.json").is_file() else {}
def podklad():
    P.mkdir(parents=True, exist_ok=True); [q.unlink() for q in P.glob("zdroj-*.tsv")]
    n, c, buf, L = 0, 0, [], 0
    def zapis():
        nonlocal buf, c, L
        if buf: c += 1; (P / f"zdroj-{c:02}.tsv").write_text("\n".join(buf) + "\n", encoding="utf-8"); buf, L = [], 0
    for h, s, r in jednotky():
        if not r: continue
        if L > DAVKA: zapis()
        if any(k not in HOT for k, *_ in r): buf.append("# " + h); s and buf.append("# Jména: " + s)
        for k, d, e, cs in r:
            n += 1
            if k in HOT: continue
            buf.append(f"{n}\t{d}\t{e}\t{cs}".replace("\n", "\\n")); L += len(e)
    zapis(); (P / "zeme.txt").write_text("\n".join(f"{o['jmeno']['en']} = {JM['tvary'].get(k, '?')}" for k, o in tvary().items()) + "\n", encoding="utf-8")
    print(n, "řádků,", c, "souborů")
def kontrola():
    pr, zle, var = {}, [], []; U = [x for _, _, r in jednotky() for x in r]
    for f in sorted(P.glob("preklad-*.tsv")):
        for i, r in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not r.strip() or r[0] == "#": continue
            m = re.fullmatch(r"(\d+)\t([^\t]+)", r)
            if not m: zle.append(f"{f.name}:{i} tvar: {r[:60]}")
            elif int(m[1]) in pr: zle.append(f"{m[1]} dvakrát")
            else: pr[int(m[1])] = m[2].strip().replace("\\n", "\n")
    for f in sorted(P.glob("oprava-*.tsv")):   # druhé čtení: číslo, nové znění, druh, proč
        for r in f.read_text(encoding="utf-8").splitlines():
            x = r.split("\t")
            if len(x) == 4 and x[0].isdigit() and int(x[0]) in pr: pr[int(x[0])] = x[1].strip().replace("\\n", "\n")
            elif r.strip() and r[0] != "#": zle.append(f"{f.name} tvar: {r[:60]}")
    o = {}
    for n, (k, d, e, c) in enumerate(U, 1):
        p = pr.pop(n, None)
        if p is None and k in HOT: o[k] = HOT[k]; continue
        if p is None: zle.append(f"{n} chybí: {e[:50]}"); continue
        if sorted(re.findall(r"\{\w+\}", p)) != sorted(re.findall(r"\{\w+\}", e)): zle.append(f"{n} proměnné: {p[:80]}")
        if re.search("[–—]", p) and not re.search("[–—]", e): zle.append(f"{n} pomlčka: {p[:80]}")
        if "\u00a0" in e and k[0] == "ui" and "\u00a0" not in p: var.append(f"{n} pevná mezera: {p[:60]}")
        if J in TIS:   # jednotně: cirka 41 000
            t, od = TIS[J]; p = re.sub(rf"\b(\d+)[ \u00a0]{t.replace('de ', '(?:de )?')}\b", lambda m: m[1] + od + "000", p)
            if J in ("da", "ro", "hr", "sl", "el") and k[0] != "ui": p = re.sub(r"(?<![\d,.])(\d{1,3})[ \u00a0](?=\d{3}(?!\d))", "\\1.", p)
        if J in RIMSKE and k[0] != "ui": q0, p = p, re.sub(r"(?<!^)\b(?:X{0,2}(?:IX|IV|V?I{0,3}))\b(?=-lea|$|[ ,.;-])", lambda m: str(sum({"I": 1, "V": 5, "X": 10}[c] * (-1 if m[0][i + 1:i + 2] and {"I": 1, "V": 5, "X": 10}[m[0][i + 1]] > {"I": 1, "V": 5, "X": 10}[c] else 1) for i, c in enumerate(m[0]))) if m[0] and J != "hu" and "entur" in e else m[0], p)
        else: q0 = p
        e0, e = e, re.sub(r"(\d+)(?:st|nd|rd|th)[ -]centur(?:y|ies)", lambda m: f"{int(m[1]) - 1}00", e) if J in SEVER else e; e = re.sub(r"([\d.,]+) thousand", lambda m: m[1] + "000" if "." not in m[1] else m[0], e)
        ce = lambda s: sorted(re.sub(r"\D", "", x) for x in re.findall(r"\d[\d.,\u00a0\u202f ]*", s))
        if k[0] != "ui" and "".join(ce(p)) != "".join(ce(e)): var.append(f"{n} čísla: {e[:70]} → {p[:70]}")
        e, p = e0, q0
        if d == "nápověda" and len(p) > 90: zle.append(f"{n} nápověda {len(p)} znaků: {p}")
        if d == "název kusu" and len(p) > 45: var.append(f"{n} název {len(p)}: {p}")
        if len(p) > 1.6 * len(e) + 12: var.append(f"{n} dlouhé ({len(e)}→{len(p)}): {p[:70]}")
        if p == e and len(e) > 25: var.append(f"{n} stejné jako anglicky: {p[:60]}")
        if J in SEVER or J in TIS: p = re.sub(r"(\d) (?=\d{3}\b)|(\d|\}) (?=(?:km²|km|m|км²|км|м|тис|млн|τ\.χλμ|χλμ|μ|°C|%|mile|miles|s)(?![\wåäö]))", lambda m: m[0][:-1] + "\u00a0", p)
        if d == "udaje.obyvatel" and J in TIS: p = re.sub("(?<=\\d)[\u00a0.,]?000\\b(?!\u00a0)", "\u00a0" + TIS[J][0].replace("[ae]", "a"), p); p = tisuce(p) if J == "hr" else p; p = re.sub(r"\b(\d*?(?:0?[1-9]|1\d))\u00a0de mii", lambda m: m[1] + ("\u00a0mii" if 0 < int(m[1]) % 100 < 20 else "\u00a0de mii"), p)   # karty.py chce počet lidí zaokrouhleně slovem
        o[k] = e[:len(e) - len(e.lstrip())] + p.strip() + e[len(e.rstrip()):]   # mezery na kraji (oddělovač ve výčtu) drží podle angličtiny
    for n in pr: zle.append(f"{n} navíc")
    s = {}
    for k, p in o.items():
        if k[0] == "k" and k[1].startswith("mesto") and k[2] in ("udaje", "vety"): s[k[1]] = s.get(k[1], 0) + len(p)
    zle += [f"karta {f}: {x} znaků, nejvýš 290" for f, x in s.items() if x > 290]
    print(len(o), "z", len(U), "přeloženo |", len(zle), "chyb,", len(var), "upozornění"); return o, zle, var
def dosad(vzor, cesta, o):
    return {k: dosad(v, cesta + (k,), o) for k, v in vzor.items()} if isinstance(vzor, dict) else [dosad(v, cesta + (i,), o) for i, v in enumerate(vzor)] if isinstance(vzor, list) else o.get(cesta, vzor)
MNOZNA = json.loads((T / "mnozna.json").read_text()); TVARY = dict(MNOZNA.get(J, {}))
def tisuce(p):   # hr: 41 tisuća, 32 tisuće, 12 tisuća
    return re.sub(r"(\d+)\u00a0tisuća", lambda m: m[0][:-1] + "e" if m[1][-1] in "234" and m[1][-2:] not in ("12", "13", "14") else m[0], p)
def slovanske(o, cesta=""):   # hr, sl: všechny tvary píše mnozna.json podle klíče
    if isinstance(o, list): return [slovanske(v, cesta) for v in o]
    if not isinstance(o, dict): return o
    if "other" in o and "one" in o: return TVARY[cesta]
    return {k: slovanske(v, f"{cesta}.{k}" if cesta else k) for k, v in o.items()}
def mnozne(o):   # ro: tvar few je other bez „de“ (2 țări × 20 de țări)
    if isinstance(o, list): return [mnozne(v) for v in o]
    if not isinstance(o, dict): return o
    o = {k: mnozne(v) for k, v in o.items()}
    return {"one": o["one"], "few": re.sub(r"^de ", "", re.sub(r"(\{\w+\})([ \u00a0])de ", r"\1\2", o["other"])), **{k: v for k, v in o.items() if k != "one"}} if set(o) == {"one", "other"} else o
def cinske(o, u, c=()):   # čínština množné číslo nemá: jen other, nebo rovnou věta jako dosud
    if isinstance(o, list): return [cinske(v, u, c) for v in o]
    if not isinstance(o, dict): return o
    if set(o) == {"one", "other"}: return o["other"] if u == "nabidka-texty" else {"other": o["other"]}
    return {k: cinske(v, u, c + (k,)) for k, v in o.items()}
def pis(p, x): p.write_text(json.dumps(x, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def vloz(o):
    for u in UI: x = dosad(cti(K / f"app/{u}/en.json"), ("ui", u), o); pis(K / f"app/{u}/{J}.json", mnozne(x) if J == "ro" else slovanske(x) if J in MNOZNA else cinske(x, u) if J[:2] == "zh" else x)
    vz, tv = cti(K / "data/jazyky/de.json"), tvary(); d = {"tvary": dict(sorted(JM["tvary"].items())), "mesta": dict(sorted(JM["mesta"].items()))}
    d["vety"] = {k: o["v", tv[k]["veta"]["en"]] for k in vz["vety"]}; d["kusy"] = {k: [{"jmeno": o["j", q["jmeno"]["en"]], "pomucka": o["h", q["pomucka"]["en"]]} for q in tv[k]["kusy"] + [q for c in tv[k].get("casti") or [] for q in c["kusy"]]] for k in vz["kusy"]}
    d["casti"] = {k: [o["casti", k, i] for i in range(len(v))] for k, v in vz["casti"].items()}; d["hranice"] = {e: o["n", e] for e in vz["hranice"]}; pis(K / f"data/jazyky/{J}.json", d)
    for f, a in karty().items():
        a["texty"][J] = dosad(a["texty"]["en"], ("k", f), o)
        if ("p", f) in o: a["foto"]["popis"][J] = o["p", f]
        pis(K / "data/karty" / f, a)
    print("vloženo")
if PRIKAZ == "hotovo": hotovo()
elif PRIKAZ == "podklad": podklad()
else:
    o, zle, var = kontrola(); print("\n".join(zle)); print("-- upozornění"); print("\n".join(var))
    if PRIKAZ == "vloz":
        if zle: sys.exit(1)
        vloz(o)
