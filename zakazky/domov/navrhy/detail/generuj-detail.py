#!/usr/bin/env python3
"""Domov, fáze 3 Detail (směr A, Smaragd 1.3): statické náčrty všech obrazovek a stavů.
Použití: python3 generuj-detail.py [prehled.json] [cilova_slozka]
Data: JSON snímek /api/prehled ve stejné složce (žádné živé načítání). Stavy (prázdný, chyba, hodně dat,
nejhorší den, offline, načítání) jsou upravené kopie snímku, mění se jen v náčrtu.
Bez <style>: jen třídy Smaragdu 1.3. Jediný inline styl je výška rámečku projektu (návrh odchylky D1 v DETAIL.md)
a šířka pruhu grafu (data). Parametry adresy: ?pismo=130 (písmo ×1,3 přes tokeny --vel-*), ?rozpocet=679
(spodní hrana dlaždic, nad kterou Přehled ustupuje), ?rezim=tmavy."""
import json, re, sys, html, os, copy
from datetime import date, timedelta

TU = os.path.dirname(os.path.abspath(__file__))
D0 = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(TU, "prehled.json")))
VYSTUP = sys.argv[2] if len(sys.argv) > 2 else TU

EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣]")
def cisty(t): return re.sub(r"\s+", " ", EMOJI.sub("", str(t)).replace("`", "").replace("**", "")).strip()
e = lambda t: html.escape(str(t))
NB = "\u202f"
cislo = lambda n: f"{round(n):,}".replace(",", NB)
kc = lambda n: cislo(n) + NB + "Kč"
ik = lambda i: f'<svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#{i}"/></svg>'
DNY = ["po", "út", "st", "čt", "pá", "so", "ne"]
POCASI = {"mostly cloudy": "převážně oblačno", "cloudy": "zataženo", "overcast": "zataženo", "partly cloudy": "polojasno",
          "clear": "jasno", "sunny": "slunečno", "rain": "déšť", "light rain": "slabý déšť", "snow": "sníh", "fog": "mlha"}
def mnozne(n, a, b, c): return f"{n} {a if n == 1 else b if 2 <= n <= 4 else c}"
def cas_z(iso): return iso[11:16].lstrip("0") if iso and len(iso) >= 16 else ""
def den_z(iso): y, mo, dd = iso[:10].split("-"); return f"{int(dd)}. {int(mo)}."


# ---------------- data → model ----------------
def priprav(d):
    m = {"chyby": set()}
    ted = date.fromisoformat(d["ted"][:10]); m["ted"] = ted
    try:
        p = re.search(r"max\s*(-?[\d,]+).*?min\s*(-?[\d,]+).*?°C\s*,\s*([^,]+)", d["pocasi"])
        mx, mn = (round(float(x.replace(",", "."))) for x in p.group(1, 2))
        m["souhrn"] = f"{DNY[ted.weekday()]} {ted.day}. {ted.month}. · {mn}–{mx}{NB}°C, {POCASI.get(p.group(3).strip().lower(), 'srážky')}"
    except Exception:
        m["souhrn"] = f"{DNY[ted.weekday()]} {ted.day}. {ted.month}."

    def datum(s):
        dd, mm, rr = [int(x) for x in s.replace(" ", "").split(".") if x]
        return date(rr, mm, dd)

    def roztrid(nazvy):
        out = {"proslo": [], "dnes": [], "tyden": [], "pozdeji": [], "opravit": [], "bez": []}
        for s in d["pripominky"]:
            if s["nazev"] not in nazvy: continue
            for x in s["polozky"]:
                cast = cisty(x["text"]).split(" › ")
                pol = {"text": cast[-1], "nad": cast[0] if len(cast) > 1 else "", "termin": None}
                if s["nazev"] == "Opravit": out["opravit"].append(pol); continue
                if not x["termin"]: out["bez"].append(pol); continue
                t = datum(x["termin"]); pol["termin"] = t
                if x["proslo"] or t < ted: out["proslo"].append(pol)
                elif t == ted: out["dnes"].append(pol)
                elif (t - ted).days <= 7: out["tyden"].append(pol)
                else: out["pozdeji"].append(pol)
        return out
    try:
        if not isinstance(d.get("pripominky"), list): raise ValueError("pripominky")
        doma = roztrid(("Domácí práce", "Opravit"))
        doma["pozdeji"] += doma.pop("bez")
        for k in d.get("kalendar") or []:
            r = re.match(r"(\d{1,2}:\d\d) (.*?)(?: \[.*\])?$", cisty(k))
            if not r: continue
            for x in doma["dnes"]:
                if x["text"] == r.group(2).strip(): x["cas"] = r.group(1); break
            else: doma["dnes"].append({"text": r.group(2).strip(), "cas": r.group(1), "termin": ted, "nad": ""})
        m["doma"] = doma; m["pocet_doma"] = sum(len(v) for v in doma.values())
        n = roztrid(("Nákupy",))
        m["nakupy"] = {"proslo": n["proslo"], "termin": n["dnes"] + n["tyden"] + n["pozdeji"], "bez": n["bez"]}
        m["pocet_nakupy"] = sum(len(v) for v in m["nakupy"].values())
    except Exception:
        m["chyby"].add("pripominky")

    otevrene = [u for u in d["ukoly_vojta"] if not u["hotovo"]]
    m["otevrene"], m["hotove"] = otevrene, [u for u in d["ukoly_vojta"] if u["hotovo"]]
    sk = []
    for u in otevrene:
        n = re.sub(r"\s*\([^)]*\)", "", re.sub(r"^\d+\.\s*", "", u["skupina"])).strip()
        if not sk or sk[-1][0] != n: sk.append((n, []))
        sk[-1][1].append(u)
    m["skupiny"] = sk

    u = d.get("ulohy") or {}
    vse = (u.get("claude", {}).get("ulohy") or []) + (u.get("launchd", {}).get("rutiny") or [])
    m["spatne"] = [x for x in vse if x.get("stav") in ("pozor", "chyba")]
    m["hlasky"] = [cisty(t) for t in (d.get("upozorneni") or [])] + [cisty(x.get("pozn") or (cisty(x["nazev"]) + " nedoběhla. Podívám se na to.")) for x in m["spatne"]]
    if not isinstance(d.get("souteze_stat"), dict) or "celkem" not in d.get("souteze_stat", {}): m["chyby"].add("souteze")
    return m


def nazev_ukolu(t):
    """Jen název úkolu (nález 9): text do první dvojtečky, tečky, závorky nebo pomlčky, bez kódu v `…`.
    Celé znění je v aria-label a title; po OK Vojty (otázka 1) v listu zespodu po klepnutí na text."""
    t = re.sub(r"`[^`]*`", "", str(t)).replace("**", ""); t = cisty(t)
    t = re.sub(r"\bcz\.minie\.([\w-]+)", r"\1", t)  # názvy rutin bez techniky
    t = re.sub(r"\s*https?://\S+", "", t)
    m_ = re.search(r":|\. | \(| – | - ", t[4:])
    r = t[:4 + m_.start()] if m_ else t
    if len(r) < 10 and m_ and m_.group() == ":":  # „GitHub: propojit účet, …“ → název i s první částí
        r = re.split(r",|\. | \(| – ", t)[0]
    if r.count("„") > r.count("“"):  # neuříznout uvozovky
        k = t.find("“", len(r)); r = t[:k + 1] if k > 0 else r.split("„")[0]
    return r.strip(" ,;")

def datum_cz(m, x):
    t = f"{x.day}. {x.month}."
    if x.year != m["ted"].year: return t + f" {x.year}"
    r = (x - m["ted"]).days
    return {0: "dnes", 1: "zítra", -1: "včera"}.get(r, f"{DNY[x.weekday()]} {t}" if 1 < r < 7 else t)


# ---------------- společné kousky ----------------
def hlavicka(nadpis, pod, h1_id="", obnovit=False, pod_id=""):
    return (f'<header class="hlavicka"><div class="na-radek"><h1{h1_id}>{nadpis}</h1><p class="slabe na-radek"{pod_id}>{pod}</p></div>'
            + (f'<button class="tlacitko ikonove" type="button" aria-label="Obnovit" data-obnovit>{ik("obnovit")}</button>' if obnovit else "") + "</header>")

def hlavicka_pod(nadpis):
    return (f'<header class="hlavicka-pod"><a class="tlacitko ikonove" href="#prehled" aria-label="Zpět na Přehled" data-zpet>{ik("zpet")}</a>'
            f'<h1>{nadpis}</h1></header>')

def karta_chyba(ikona, nadpis, co, cas=""):
    """Chyba patří do karty (šablona Stav): nadpis zůstane, 1 věta, akce v záhlaví, obsah ostatních karet zůstává."""
    return (f'<section class="karta chyba"><h2>{ik(ikona)}{nadpis}<button class="tlacitko" type="button" data-obnovit>Zkusit znovu</button></h2>'
            f'<p class="slabe">{co}{" · " + cas if cas else ""}</p></section>')

def vlevo(html_):
    """Na střední a široké jen levý sloupec (R12: přes střed okna = ohyb skládačky nesmí jít text).
    .mrizka má od 600 px 2 sloupce; <template> je sourozenec bez boxu, takže obsah není :only-child
    (ten by se roztáhl přes oba sloupce) a na kompaktní nepřidá mezeru. Prozatímní řešení, návrh D6."""
    return f'<div class="mrizka">{html_}<template></template></div>'

def obrazovka_stav(ikona, nadpis, veta, akce="Zkusit znovu", cas="", sloupec=True):
    if sloupec: return vlevo(obrazovka_stav(ikona, nadpis, veta, akce, cas, False))
    return (f'<div class="karta"><div class="prazdne" role="status">{ik(ikona)}<b>{nadpis}</b>{veta}'
            + (f'<br><button class="tlacitko" type="button" data-obnovit>{ik("obnovit")}{akce}</button>' if akce else "")
            + (f'<p>{cas}</p>' if cas else "") + "</div></div>")

def kostra_karta(nadpis, ikona, radku=2, akce=""):
    return (f'<section class="karta" aria-busy="true"><h2>{ik(ikona)}{nadpis}{akce}</h2>'
            + "".join('<span class="kostra"></span>' if i < radku - 1 else '<span class="kostra kratka"></span>' for i in range(radku)) + "</section>")


# ---------------- Přehled ----------------
def hlaska_prehled(m, st):
    if st == "offline":
        return f'<div class="hlaska" role="status" data-hlaska>{ik("offline")}<span class="na-radek">Offline · data z {m["cas_dat"]} · odškrtávat půjde po připojení</span></div>'
    if not m["hlasky"]: return ""
    t = m["hlasky"][0] if len(m["hlasky"]) == 1 else f'{mnozne(len(m["hlasky"]), "věc potřebuje", "věci potřebují", "věcí potřebuje")} pozornost'
    return f'<a class="hlaska pozor" href="#minie" data-hlaska>{ik("pozor")}<span class="na-radek">{e(t)}</span>{ik("dal")}</a>'

def radky_dnes(m):
    """Nejvýš 2 řádky a.radek, tvar „co počet · názvy“. Víc dnešních věcí se slije do jednoho řádku, karta neroste."""
    dd, pr = m["doma"]["dnes"], m["doma"]["proslo"]
    h = ""
    if dd:
        cas = (dd[0].get("cas", "") + " ") if len(dd) == 1 and dd[0].get("cas") else ""
        h += f'<a class="radek" href="#ukoly-dnes"><span class="na-radek"><b>{len(dd)} dnes</b> · {cas}{e(", ".join(x["text"] for x in dd))}</span>{ik("dal")}</a>'
    if pr:
        h += f'<a class="radek prosle" href="#ukoly-proslo"><span class="na-radek"><b>{len(pr)} po termínu</b> · {e(", ".join(x["text"] for x in pr))}</span>{ik("dal")}</a>'
    if not h:
        return '<p class="slabe">Dnes nic. Užij si to.</p>'
    # krok 1 ustupování (Smaragd 1.3): obojí do 1 řádku; appka ho zapne, jen když se dlaždice nevejdou
    sl = " · ".join(x for x in [f"{len(dd)} dnes" if dd else "", f"{len(pr)} po termínu" if pr else ""] if x)
    h += f'<template data-krok1><a class="radek{" prosle" if pr else ""}" href="#ukoly"><span class="na-radek"><b>{sl}</b></span>{ik("dal")}</a></template>'
    return h

def karta_dnes(m, st):
    if st == "nacitani": return kostra_karta("Dnes", "dnes", 2)
    if "pripominky" in m["chyby"]: return karta_chyba("dnes", "Dnes", "Připomínky se nenačetly, ostatní je v pořádku")
    return f'<section class="karta" data-karta-dnes><h2>{ik("dnes")}Dnes <span class="stitek">z Připomínek</span></h2>{radky_dnes(m)}</section>'

def ukol_prehled(u):
    return (f'<label class="ukol"><input type="checkbox" aria-label="{e(cisty(u["text"]))}"{" checked" if u["hotovo"] else ""}>'
            f'<span class="na-radek">{e(nazev_ukolu(u["text"]))}</span></label>')

def karta_vojta(m, st):
    n = len(m["otevrene"])
    akce = f'<a class="tlacitko" href="#ukoly-vojta" aria-label="Všechny úkoly pro Vojtu, {n}">Všechny úkoly {n}</a>'
    if st == "nacitani": return kostra_karta('Pro Vojtu <span class="osoba" aria-label="Vojta">V</span>', "ukol", 3)
    if not n: return ""  # karta bez obsahu se neukazuje (Smaragd)
    return (f'<section class="karta"><h2>{ik("ukol")}Pro Vojtu <span class="osoba" aria-label="Vojta">V</span></h2>'
            + "".join(ukol_prehled(u) for u in m["otevrene"][:2]) + f'<div class="tlacitka">{akce}</div></section>')

DLAZDICE = [("Knihy", "dokument", "#projekt/knizni-nakupy", "knihy"), ("Soutěže", "soutez", "#souteze", "souteze"),
            ("LEGO", "cena", "#projekt/lego-hlidac", None), ("Rodokmeny", "rodokmen", "#projekt/rodokmen", None),
            ("Budovy", "domacnost", "#projekt/dum-puchlovice", None), ("Všechny", "dal", "#projekty", None)]

def ziskano(d, klic):
    try:
        return d["knihy"]["penize"]["vydelano"] if klic == "knihy" else d["souteze_stat"]["celkem"]["ziskano_kc"] if klic == "souteze" else 0
    except Exception:
        return 0  # bez dat dlaždice bez čísla, nikdy „—“

def dlazdice(d, st):
    h = '<nav class="dlazdice male" aria-label="Projekty" data-dlazdice>'
    for n, i, u, k in DLAZDICE:
        c = 0 if st == "nacitani" else ziskano(d, k)
        al = ' aria-label="Všechny projekty"' if n == "Všechny" else (f' aria-label="{n}, získáno {kc(c)}"' if c else "")
        h += f'<a href="{u}"{al}>{ik(i)}<b class="na-radek">{n}</b>' + (f"<span>{kc(c)}</span>" if c else "") + "</a>"
    return h + "</nav>"

def obrazovka_prehled(d, m, st):
    pod = '<span class="kostra kratka"></span>' if st == "nacitani" else e(m["souhrn"])
    hl = "" if st == "nacitani" else hlaska_prehled(m, st)
    pocet_upoz = len(m["hlasky"])
    return f"""<main class="obrazovka prehledova" data-sablona="prehled" data-obrazovka="prehled" data-upozorneni="{pocet_upoz}">
{hlavicka("Přehled", pod, "", True, ' data-souhrn')}
{vlevo(hl) if hl else ""}
<div class="mrizka">{karta_dnes(m, st)}{karta_vojta(m, st)}</div>
{dlazdice(d, st)}
</main>"""


# ---------------- Úkoly ----------------
def radek_cteni(m, p, prosle=False):
    vpravo = (p.get("cas") + " " if p.get("cas") else "") + (datum_cz(m, p["termin"]) if p.get("termin") else "")
    nad = f'<span class="slabe"> · {e(p["nad"])}</span>' if p.get("nad") else ""
    return f'<div class="radek{" prosle" if prosle else ""}"><span>{e(p["text"])}{nad}</span><span class="vpravo">{vpravo.strip()}</span></div>'

def skupina(nazev, klic, obsah, pocet, sbalit=False):
    """Skupina seznamu (Smaragd Seznam): .oddil + karta. Víc než 15 řádků: prvních 10 a zbytek sbalený v „Dalších n“."""
    if not pocet: return ""
    if isinstance(obsah, list):
        obsah = "".join(obsah[:10]) + f'<details data-klic="{klic}-dalsi"><summary>Dalších {len(obsah) - 10}</summary>{"".join(obsah[10:])}</details>' if len(obsah) > 15 and not sbalit else "".join(obsah)
    if sbalit:
        return f'<section id="{klic}"><div class="karta"><details data-klic="{klic}"><summary>{e(nazev)} ({pocet})</summary>{obsah}</details></div></section>'
    return f'<section id="{klic}"><h3 class="oddil">{e(nazev)} ({pocet})</h3><div class="karta">{obsah}</div></section>'

def sk_cteni(m, pol, nazev, klic, prosle=False, sbalit=False):
    return skupina(nazev, klic, [radek_cteni(m, p, prosle) for p in pol], len(pol), sbalit)

def ukol_cely(u):
    t = cisty(u["text"])
    return (f'<label class="ukol{" hotovo" if u["hotovo"] else ""}"><input type="checkbox" aria-label="{e(t)}"{" checked" if u["hotovo"] else ""}>'
            f'<span class="na-dva-radky" title="{e(t)}">{e(nazev_ukolu(u["text"]))}</span></label>')

def panel_doma(d, m, st):
    h2 = '<h2 data-panel-nadpis>Doma <span class="osoba oba">oba</span></h2>'
    if st == "nacitani": return h2 + kostra_karta("Po termínu", "dnes", 2) + kostra_karta("Tento týden", "kalendar", 3)
    if "pripominky" in m["chyby"]: return h2 + karta_chyba("chyba", "Doma", "Připomínky se nenačetly. Úkoly pro Vojtu jsou v pořádku")
    dm = m["doma"]
    if not m["pocet_doma"]:
        return h2 + obrazovka_stav("hotovo", "Doma je hotovo.", "Nové věci přibudou z Připomínek každé ráno v 7:00.", akce="", sloupec=False)
    cas = cas_z(d["export_cas"].replace(" ", "T"))
    return (h2 + f'<p class="slabe">Z Připomínek, jen ke čtení · odškrtni v Připomínkách · stav z {cas}</p>'
            + sk_cteni(m, dm["proslo"], "Po termínu", "ukoly-proslo", True) + sk_cteni(m, dm["dnes"], "Dnes", "ukoly-dnes")
            + sk_cteni(m, dm["tyden"], "Tento týden", "ukoly-tyden") + sk_cteni(m, dm["opravit"], "Opravit", "ukoly-opravit")
            + sk_cteni(m, dm["pozdeji"], "Později", "ukoly-pozdeji", sbalit=True))

def panel_vojta(m, st):
    h2 = '<h2 data-panel-nadpis>Pro Vojtu <span class="osoba" aria-label="Vojta">V</span></h2>'
    if st == "nacitani": return h2 + kostra_karta("U Macu", "ukol", 4)
    h = ""
    if not m["otevrene"]:
        h = obrazovka_stav("hotovo", "Nic nečeká.", "Všechny úkoly pro Vojtu jsou hotové.", akce="", sloupec=False)
    for i, (n, uu) in enumerate(m["skupiny"]):
        # poslední skupina sbalená; při víc než 15 otevřených úkolech otevřená jen 1. skupina (sekce do 2 obrazovek)
        sbal = i > 0 and (len(m["otevrene"]) > 15 or (i == len(m["skupiny"]) - 1 and len(m["skupiny"]) > 2))
        h += skupina(n, f"vojta-{i}", [ukol_cely(u) for u in uu], len(uu), sbalit=sbal)
    h += skupina("Hotovo", "vojta-hotovo", "".join(ukol_cely(u) for u in m["hotove"]), len(m["hotove"]), True)
    return h2 + h

def obrazovka_ukoly(d, m, st):
    pod = "" if st == "nacitani" else ("Doma — · " if "pripominky" in m["chyby"] else f'Doma {m["pocet_doma"]} · ') + f'Pro Vojtu {len(m["otevrene"])}'
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="ukoly" hidden>
{hlavicka("Úkoly · Doma", pod.replace("Doma — · ", ""), ' id="ukoly-nadpis"')}
<div class="prepinac" role="group" aria-label="Seznam" data-prepinac><button type="button" data-volba="doma" aria-pressed="true">Doma</button><button type="button" data-volba="vojta" aria-pressed="false">Pro Vojtu</button></div>
<div class="mrizka">
<div data-panel="doma">{panel_doma(d, m, st)}</div>
<div data-panel="vojta">{panel_vojta(m, st)}</div>
</div>
</main>"""


# ---------------- Nákupy ----------------
def obrazovka_nakupy(d, m, st):
    if st == "nacitani":
        telo = '<p class="slabe"><span class="kostra kratka"></span></p>' + kostra_karta("Nákupy", "nakupy", 5)
        pod = ""
    elif "pripominky" in m["chyby"]:
        pod, telo = "z Připomínek", obrazovka_stav("chyba", "Nákupní seznam se nenačetl", "Zkusím to znovu při obnovení. Seznam máš i v Připomínkách.", cas="Naposledy načteno v 7:00")
    elif not m["pocet_nakupy"]:
        pod, telo = "z Připomínek", obrazovka_stav("nakupy", "Nic nechybí.", "Co dopíšeš do seznamu Nákupy v Připomínkách, objeví se tu ráno.", akce="")
    else:
        n = m["nakupy"]; cas = cas_z(d["export_cas"].replace(" ", "T"))
        pod = f'{m["pocet_nakupy"]} položek · jen ke čtení · stav z {cas}'
        hledat = ('<label class="pole"><span>Hledat v nákupech</span><input type="search" placeholder="např. kapesníky" data-hledat autocomplete="off"></label>'
                  if m["pocet_nakupy"] >= 50 else "")
        bez = n["bez"]
        radky = [radek_cteni(m, p) for p in bez]
        poz = ('<p class="slabe">V seznamu jsou zatím i svatba a úkoly. Rozdělení v Připomínkách čeká na vaše OK.</p>'
               if any(k in " ".join(p["text"] for p in bez).lower() for k in ("dj", "prstýnky", "obřad")) else "")
        telo = ((vlevo(f"<div>{poz}{hledat}</div>") if poz or hledat else "") + '<div class="mrizka" data-skupiny>'
                + "".join(x for x in [sk_cteni(m, n["proslo"], "Po termínu", "nakupy-proslo", True), sk_cteni(m, n["termin"], "S termínem", "nakupy-termin"),
                                      skupina("Bez termínu", "nakupy-bez", radky, len(bez))] if x)
                + '</div><div class="prazdne" data-nic hidden><b>Nic takového v seznamu není.</b>Zkus jiné slovo.</div>')
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="nakupy" hidden>
{hlavicka("Nákupy", pod)}
{telo}
</main>"""


# ---------------- Projekty ----------------
def obrazovka_projekty(d, m, st):
    p = {x["slozka"]: x for x in d.get("projekty") or []}
    def pocet(s, a, b, c):
        n = p.get(s, {}).get("pocet")
        return f'<span class="slabe"> · {mnozne(n, a, b, c)}</span>' if n else ""
    k = d.get("knihy") or {}; l = (d.get("lego") or {}).get("stats") or {}; mj = d.get("majetek") or {}
    rady = []
    if "knizni-nakupy" in p: rady.append(("Knihy", "#projekt/knizni-nakupy", f'<span class="slabe"> · {mnozne(k["nalezeno"], "tip", "tipy", "tipů")}</span>' if k.get("nalezeno") else ""))
    rady.append(("Soutěže", "#souteze", f'<span class="slabe"> · získáno {kc(ziskano(d, "souteze"))}</span>' if ziskano(d, "souteze") else ""))
    if "lego-hlidac" in p: rady.append(("LEGO", "#projekt/lego-hlidac", f'<span class="slabe"> · {mnozne(l["deals"], "příležitost", "příležitosti", "příležitostí")}</span>' if l.get("deals") else ""))
    if "rodokmen" in p: rady.append(("Rodokmeny", "#projekt/rodokmen", pocet("rodokmen", "osoba", "osoby", "osob")))
    if "dum-puchlovice" in p: rady.append(("Budovy", "#projekt/dum-puchlovice", pocet("dum-puchlovice", "dům", "domy", "domů")))
    rady.append(("Majetek", "#majetek", f'<span class="slabe"> · {mnozne(mj.get("polozek", 0), "věc", "věci", "věcí")}</span>' if mj.get("polozek") else ""))
    if "domacnost" in p: rady.append(("Návody k domu", "#projekt/domacnost", ""))
    if "tovarna" in p: rady.append(("Náhledy z Továrny", "#projekt/tovarna", ""))
    radky = "".join(f'<a class="radek" href="{u}"><span class="na-radek">{n}{v}</span>{ik("dal")}</a>' for n, u, v in rady)
    upoz = len(m["hlasky"])
    stav = "Stav Minie" + (f'<span class="slabe"> · {mnozne(upoz, "upozornění", "upozornění", "upozornění")}</span>' if upoz else '<span class="slabe"> · vše běží</span>')
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="projekty" hidden>
{hlavicka("Projekty", mnozne(len(rady), "projekt", "projekty", "projektů"))}
<div class="mrizka">
<section class="karta">{radky}</section>
<section><h2 class="oddil">Minie</h2><div class="karta"><a class="radek" href="#minie"><span class="na-radek">{stav}</span>{ik("dal")}</a></div></section>
</div>
</main>"""


# ---------------- Soutěže (úroveň 2, Detail) ----------------
def md_jednoduse(t):
    out, seznam = [], False
    for r in str(t).split("\n"):
        if r.startswith("SOUHRN:"): continue
        x = e(cisty(r)); x = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", x)
        if re.match(r"^\s*([-*]|\d+\.)\s", r):
            if not seznam: out.append("<ul>"); seznam = True
            out.append("<li>" + re.sub(r"^([-*]|\d+\.)\s*", "", x) + "</li>"); continue
        if seznam: out.append("</ul>"); seznam = False
        if x: out.append(f"<p>{x}</p>")
    if seznam: out.append("</ul>")
    return '<div class="md">' + "".join(out) + "</div>"

def obrazovka_souteze(d, m, st):
    if st == "nacitani":
        telo = '<div class="mrizka"><div>' + kostra_karta("Dnes", "soutez", 1) + kostra_karta("Výhry", "soutez", 3) + '</div><div>' + kostra_karta("Celkem", "cena", 2) + "</div></div>"
    elif "souteze" in m["chyby"]:
        telo = obrazovka_stav("chyba", "Soutěže se nenačetly", "Statistiku přepisuji každé ráno v 6:15. Zkusím to znovu při obnovení.", cas="Ostatní části appky jsou v pořádku")
    else:
        s = d["souteze_stat"]; c = s["celkem"]
        souhrn = cisty((d.get("souteze") or "").split("\n")[0].replace("SOUHRN:", "")).strip()
        odp = (souhrn[0].upper() + souhrn[1:]) if souhrn else "Dnes se nehrálo"
        vyhry = sorted(s.get("vyhry") or [], key=lambda v: v["datum"], reverse=True)
        vyhry = sorted(vyhry, key=lambda v: (v["stav"] == "uplatněno", "dnes" not in v["stav"]))  # dnešní akce, pak další s akcí, nejnovější nahoře
        def rv(v):
            akce = v["stav"] != "uplatněno"
            return (f'<div class="radek"><span>{e(cisty(v["nazev"]))}<span class="slabe"> · {e(v["stav"])}</span></span>'
                    f'<span class="vpravo">{kc(v["hodnota_kc"])}</span></div>') if not akce else (
                    f'<div class="radek"><span><b>{e(cisty(v["nazev"]))}</b><span class="slabe"> · {e(v["stav"])}</span></span>'
                    f'<span class="vpravo">{kc(v["hodnota_kc"])}</span></div>')
        nv = len(vyhry)
        karta_vyhry = (f'<section class="karta"><h2>{ik("soutez")}Výhry {nv}</h2>' + "".join(rv(v) for v in vyhry[:3])
                       + (f'<div class="tlacitka"><button class="tlacitko" type="button" data-list="vyhry" aria-label="Všechny výhry, {nv}">Všechny {nv}</button></div>' if nv > 3 else "") + "</section>") if nv else '<section class="karta"><h2>' + ik("soutez") + 'Výhry</h2><p class="slabe">Zatím nic. Losuje se průběžně.</p></section>'
        brzy = s.get("brzy_vysledky") or []
        rb = lambda b: f'<div class="radek"><span>{e(cisty(b["nazev"]))}</span><span class="vpravo">{den_z(b["kdy"])}</span></div>'
        karta_brzy = (f'<section class="karta"><h2>{ik("kalendar")}Brzy výsledky</h2>' + "".join(rb(b) for b in brzy[:3])
                      + (f'<div class="tlacitka"><button class="tlacitko" type="button" data-list="brzy" aria-label="Všechny brzké výsledky, {len(brzy)}">Všechny {len(brzy)}</button></div>' if len(brzy) > 3 else "") + "</section>") if brzy else ""
        os_ = s.get("osoby") or {}
        # bez .vpravo (při 200 % písma přetékalo) a bez Kč: získáno je jen v kartě Celkem (K3)
        kdo = "".join(f'<div class="radek"><span><span class="osoba" aria-label="{jm}">{jm[0]}</span> {jm}<span class="slabe"> · hráno {cislo(o["hrano"])} · výhry {o["vyhrano"]}</span></span></div>'
                      for jm, o in [("Vojta", os_.get("vojta")), ("Anička", os_.get("anicka"))] if o)
        tydny = s.get("po_tydnech") or []
        mx = max([t["hrano"] for t in tydny] or [1])
        graf = "".join(f'<div class="pruh"><span>{den_z(t["tyden"])}</span><span class="vpravo">hráno {t["hrano"]} · výhry {t["vyhrano"]}</span>'
                       f'<div class="stopa"><div style="width:{round(100 * t["hrano"] / mx)}%"></div></div></div>' for t in tydny[-8:])
        ces = f'{str(c["win_rate"]).replace(".", ",")}{NB}%'
        telo = f"""<div class="mrizka">
<div>
<div class="hlaska" role="status">{ik("soutez")}<span>{e(odp)}</span></div>
{karta_vyhry}
</div>
<div>
<section class="karta"><h2>{ik("cena")}Celkem</h2><div class="radek"><span>Získáno</span><span class="vpravo">{kc(c["ziskano_kc"])}</span></div><p class="slabe">Hráno {cislo(c["hrano"])} · čeká na los {cislo(c["cekame"])} · úspěšnost {ces}</p></section>
{karta_brzy}
{f'<section class="karta"><h2>{ik("info")}Kdo hraje</h2>{kdo}</section>' if kdo else ""}
{f'<section class="karta"><details data-klic="tydny"><summary>Po týdnech</summary>{graf}</details></section>' if graf else ""}
<section class="karta"><details data-klic="souteze-dnes"><summary>Celý dnešní přehled od Minie</summary>{md_jednoduse(d.get("souteze") or "")}</details></section>
<p class="slabe">Data z {den_z(s["cas"])} {cas_z(s["cas"])}</p>
</div>
</div>
<div class="list-pozadi" data-list-okno="vyhry" hidden><div class="list" role="dialog" aria-label="Všechny výhry"><h2>Výhry {nv}</h2>{"".join(rv(v) for v in vyhry)}<div class="akce-dole"><button class="tlacitko plne" type="button" data-zavrit>Zavřít</button></div></div></div>
<div class="list-pozadi" data-list-okno="brzy" hidden><div class="list" role="dialog" aria-label="Brzy výsledky"><h2>Brzy výsledky {len(brzy)}</h2>{"".join(rb(b) for b in brzy)}<div class="akce-dole"><button class="tlacitko plne" type="button" data-zavrit>Zavřít</button></div></div></div>"""
    return f"""<main class="obrazovka prehledova" data-sablona="detail" data-obrazovka="souteze" hidden>
{hlavicka_pod("Soutěže")}
{telo}
</main>"""


# ---------------- Majetek (úroveň 2, Seznam) ----------------
def obrazovka_majetek(d, m, st):
    mj = d.get("majetek") or {}
    if st == "nacitani":
        pod, telo = '<span class="kostra kratka"></span>', kostra_karta("K ověření", "info", 3)
    elif not isinstance(mj.get("kategorie"), list):
        pod, telo = "", obrazovka_stav("chyba", "Majetek se nenačetl", "Soupis je v pořádku, jen se teď nepřečetl. Zkusím to znovu při obnovení.", cas="Naposledy načteno 16. 12. 21:28")
    elif not mj.get("polozek"):
        pod, telo = "", obrazovka_stav("info", "Zatím nic nesepsaného.", "Majetek sepisuje Minie z fotek. Pošli jí fotku poličky a doplní ho.", akce="")
    else:
        kat = [k for k in mj["kategorie"] if k["polozek"]]
        overit = [(k["nazev"], p) for k in kat for p in k["polozky"] if p.get("overit")]
        rad = lambda p, kn="": (f'<div class="radek"><span>{e(p["nazev"])}<span class="slabe"> · {e(kn + " · " if kn else "")}{e(p.get("misto") or "")}</span></span>'
                                + (f'<span class="vpravo">{p["pocet"]} ks</span>' if (p.get("pocet") or 1) > 1 else "") + "</div>")
        pod = f'{mnozne(mj["polozek"], "věc", "věci", "věcí")} · {mj.get("k_overeni", len(overit))} k ověření · stav z {den_z(mj["aktualizovano"])}'
        telo = '<div class="mrizka">' + skupina("K ověření", "majetek-overit", [rad(p, kn) for kn, p in overit], len(overit))
        if mj.get("navrhy_prodeje"):
            telo += skupina("Návrhy prodeje", "majetek-prodej", "".join(f'<div class="radek"><span>{e(cisty(str(x)))}</span></div>' for x in mj["navrhy_prodeje"]), len(mj["navrhy_prodeje"]))
        telo += "".join(skupina(k["nazev"], "majetek-" + k["kategorie"], "".join(rad(p) for p in k["polozky"]), k["polozek"], True) for k in kat) + "</div>"
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="majetek" hidden>
{hlavicka_pod("Majetek")}
<p class="slabe">{pod}</p>
{telo}
</main>"""


# ---------------- Stav Minie (úroveň 2, Detail) ----------------
STAV = {"ok": ("ok", "běží"), "pozor": ("pozor", "pozor"), "chyba": ("chyba", "chyba"), "ceka": ("", "čeká na 1. běh"), "vypnuto": ("", "vypnuto")}
def obrazovka_minie(d, m, st):
    if st == "nacitani":
        telo = kostra_karta("Stav", "rutiny", 2)
    elif not isinstance(d.get("ulohy"), dict):
        telo = obrazovka_stav("chyba", "Stav Minie se nenačetl", "Přehled rutin se nepřečetl, Minie ale může běžet dál. Zkusím to znovu při obnovení.", cas="Naposledy načteno 16. 12. 21:28")
    else:
        u = d.get("ulohy") or {}
        cl = (u.get("claude") or {}).get("ulohy") or []; ld = (u.get("launchd") or {}).get("rutiny") or []
        kontrola = cas_z(u.get("ted") or d["ted"])
        n = len(m["hlasky"])
        rut = "rutiny běží" if not m["spatne"] else mnozne(len(m["spatne"]), "rutina nedoběhla", "rutiny nedoběhly", "rutin nedoběhlo")
        odp = (f'<div class="hlaska ok" role="status">{ik("hotovo")}<span>Vše běží · kontrola {kontrola}</span></div>' if not n else
               f'<div class="hlaska pozor" role="status">{ik("pozor")}<span>{mnozne(n, "upozornění", "upozornění", "upozornění")} · {rut} · kontrola {kontrola}</span></div>')
        upoz = (f'<section class="karta"><h2>{ik("pozor")}Co potřebuje pozornost</h2>' + "".join(f'<div class="radek"><span>{e(t)}</span></div>' for t in m["hlasky"]) + "</section>") if n else ""
        lim = d.get("limity")
        limity = (f'<section class="karta"><h2>{ik("info")}Limity Claude</h2><div class="radek"><span>5 h</span><span class="vpravo">zbývá {lim["pet_hodin_zbyva"]}{NB}% (do {lim["pet_hodin_do"]})</span></div>'
                  f'<div class="radek"><span>Týden</span><span class="vpravo">zbývá {lim["tyden_zbyva"]}{NB}%</span></div></section>') if isinstance(lim, dict) else ""  # bez pole se nevykreslí nic
        def rr(x):
            tr, txt = STAV.get(x.get("stav"), ("", x.get("stav", "")))
            return (f'<div class="radek"><span>{e(cisty(x["nazev"]))}<span class="slabe"> · {e(x.get("kdy", ""))}</span></span>'
                    f'<span class="stitek{" " + tr if tr else ""}"><span class="tecka"></span>{txt}</span></div>')
        tz = u.get("trezor") or {}
        casy = [("Připomínky a kalendář", d.get("export_cas", "").replace(" ", "T")), ("Soutěže", d.get("souteze_cas", "")),
                ("Úlohy Minie", (u.get("claude") or {}).get("cas", "")), ("Majetek", (d.get("majetek") or {}).get("aktualizovano", "")), ("Domov", d["ted"])]
        rc = "".join(f'<div class="radek"><span>{n}</span><span class="vpravo">{den_z(c)} {cas_z(c)}</span></div>' for n, c in casy if c)
        telo = f"""<div class="mrizka">
<div>{odp}{upoz}{limity}</div>
<div>
<section class="karta"><details data-klic="ulohy-minie"><summary>Úlohy Minie ({len(cl)})</summary>{"".join(rr(x) for x in cl)}</details></section>
<section class="karta"><details data-klic="rutiny-macu"><summary>Rutiny Macu ({len(ld)})</summary>{"".join(rr(x) for x in ld)}</details></section>
{f'<section class="karta">{rr(dict(tz, kdy="stále"))}</section>' if tz else ""}
<section class="karta"><details data-klic="casy"><summary>Odkud a kdy jsou data</summary>{rc}</details></section>
</div>
</div>"""
    return f"""<main class="obrazovka prehledova" data-sablona="detail" data-obrazovka="minie" hidden>
{hlavicka_pod("Stav Minie")}
{telo}
</main>"""


# ---------------- Projekt (úroveň 2, rámeček) ----------------
def obrazovka_projekt():
    # D1 (návrh odchylky): Smaragd nemá třídu pro rámeček projektu na zbylou výšku. Výška z tokenů: hlavička-pod 60 + lišta + okraje.
    return """<main class="obrazovka prehledova" data-sablona="projekt" data-obrazovka="projekt" hidden>
<header class="hlavicka-pod"><a class="tlacitko ikonove" href="#prehled" aria-label="Zpět na Přehled" data-zpet>""" + ik("zpet") + """</a><h1 data-projekt-nazev>Projekt</h1></header>
<iframe title="Projekt" data-ramec style="display:block;width:100%;height:calc(100dvh - 60px - var(--vyska-listy) - var(--m-5) - env(safe-area-inset-top) - env(safe-area-inset-bottom));border:0;border-radius:var(--zaobleni-l);background:var(--plocha)"></iframe>
</main>"""


def lista(st):
    cile = [("prehled", "kocka", "Přehled"), ("ukoly", "ukol", "Úkoly"), ("nakupy", "nakupy", "Nákupy"), ("projekty", "projekty", "Projekty")]
    return '<nav class="lista" aria-label="Sekce">' + "".join(f'<a href="#{k}" data-cil="{k}">{ik(i)}{n}</a>' for k, i, n in cile) + "</nav>"


JS = r"""
"use strict";
const P = new URLSearchParams(location.search), STAV = "__STAV__";
if (P.get("rezim")) document.documentElement.dataset.rezim = P.get("rezim");
// Písmo 130 %: zvětší všechny velikosti písma Smaragdu (tokeny --vel-*), jako zvětšení textu v telefonu
if (P.get("pismo")) { const k = +P.get("pismo") / 100, cs = getComputedStyle(document.documentElement);
  for (const v of ["xs", "s", "ms", "m", "karta", "l", "cislo", "xl", "xxl"]) document.documentElement.style.setProperty(`--vel-${v}`, parseFloat(cs.getPropertyValue(`--vel-${v}`)) * k + "px"); }
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const UROVEN2 = { souteze: "Soutěže", minie: "Stav Minie", majetek: "Majetek", projekt: "Projekt" };
const NAZVY = { prehled: "Přehled", ukoly: "Úkoly", nakupy: "Nákupy", projekty: "Projekty", ...UROVEN2 };
const PROJ = { "knizni-nakupy": "Knihy", "lego-hlidac": "LEGO", rodokmen: "Rodokmeny", "dum-puchlovice": "Budovy", domacnost: "Návody k domu", tovarna: "Náhledy z Továrny" };
// Smaragdové flexové komponenty (.prepinac, .hlaska, .radek) přebijí atribut hidden, proto skrývá inline display
const skryj = (el, ano) => { if (el) el.style.display = ano ? "none" : ""; };
const siroke = () => matchMedia("(min-width: 600px)").matches;
let predchozi = "prehled";

function toast(t) { const el = $("#toast"); el.innerHTML = `<svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#${STAV === "offline" ? "offline" : "hotovo"}"/></svg><span>${t}</span>`;
  el.classList.add("videt"); clearTimeout(toast.c); toast.c = setTimeout(() => el.classList.remove("videt"), 2600); }

// Úkoly: na kompaktní volba Doma · Pro Vojtu (pamatuje se na zařízení, výchozí Doma), od 600 px oba panely vedle sebe
function volba(k, uloz) {
  const s = siroke();
  skryj($("[data-prepinac]"), s);
  $$("[data-volba]").forEach(b => b.setAttribute("aria-pressed", b.dataset.volba === k));
  $$("[data-panel]").forEach(p => p.hidden = !s && p.dataset.panel !== k);
  $$("[data-panel-nadpis]").forEach(h => h.hidden = !s);
  $("#ukoly-nadpis").textContent = s ? "Úkoly" : k === "vojta" ? "Úkoly · Pro Vojtu" : "Úkoly · Doma";
  if (uloz) try { localStorage.setItem("domov-ukoly", k); } catch (_) {}
}

// Dlaždice od 600 px: dva rozcestníky po 3 v .mrizka, mezera mřížky padne na střed okna (ohyb). Na kompaktní jeden
// rozcestník 3 × 2 (v .mrizka by mezi řadami bylo 36 px místo 8). Prozatímní řešení v JS, návrh D6 to dělá v CSS.
function dlazdiceRozdel() {
  const n1 = $("[data-dlazdice]"); if (!n1) return;
  let ob = n1.closest("[data-dlazdice-obal]");
  if (siroke() && !ob) {
    ob = document.createElement("div"); ob.className = "mrizka"; ob.dataset.dlazdiceObal = "";
    n1.before(ob); ob.appendChild(n1);
    const n2 = document.createElement("nav"); n2.className = "dlazdice male"; n2.setAttribute("aria-label", "Projekty, další");
    $$("a", n1).slice(3).forEach(a => n2.appendChild(a)); ob.appendChild(n2);
  } else if (!siroke() && ob) {
    const n2 = ob.lastElementChild; $$("a", n2).forEach(a => n1.appendChild(a)); ob.before(n1); ob.remove();
  }
}
const dlazdiceDole = () => Math.max(...$$('[data-obrazovka="prehled"] .dlazdice').map(x => x.getBoundingClientRect().bottom)) + scrollY;

// Přehled: pořadí ustupování ze Smaragdu 1.3, podle změřené spodní hrany dlaždic (ne podle velikosti okna)
function ustup() {
  const o = $('[data-obrazovka="prehled"]'); if (o.hidden) return;
  const karta = $("[data-karta-dnes]"), t1 = karta && $("template[data-krok1]", karta), hl = $("[data-hlaska]"), sh = $("[data-souhrn]");
  if (!ustup.puvodni && karta) ustup.puvodni = karta.innerHTML;
  if (karta && ustup.puvodni) karta.innerHTML = ustup.puvodni;
  skryj(hl, false); if (sh && sh.dataset.text) sh.textContent = sh.dataset.text;
  const dl = $("[data-dlazdice]"), lis = $(".lista");
  const mez = () => P.get("rozpocet") ? +P.get("rozpocet") : (innerWidth < 840 ? lis.getBoundingClientRect().top - 24 : innerHeight);
  const venku = () => dlazdiceDole() > mez();
  document.body.dataset.krok = 0;
  const kt = karta && $("template[data-krok1]", karta);
  if (venku() && kt) { $$("a.radek", karta).forEach(a => a.remove()); karta.appendChild(kt.content.cloneNode(true)); document.body.dataset.krok = 1; }
  if (venku() && hl) {
    skryj(hl, true); document.body.dataset.krok = 2;
    const n = +o.dataset.upozorneni;
    if (sh && n) { sh.dataset.text = sh.dataset.text || sh.textContent; const h0 = sh.offsetHeight; sh.textContent += ` · ${n} upozornění`; if (sh.scrollWidth > sh.clientWidth + 1 || sh.offsetHeight > h0) sh.textContent = sh.dataset.text; }
  }
  document.body.dataset.dlazdiceDole = Math.round(dlazdiceDole());
}

function ukaz() {
  const h = decodeURIComponent(location.hash.slice(1)) || "prehled";
  let cil = h.startsWith("ukoly") ? "ukoly" : h.startsWith("projekt/") ? "projekt" : h;
  if (!$(`[data-obrazovka="${cil}"]`)) cil = "prehled";
  $$("[data-obrazovka]").forEach(o => o.hidden = o.dataset.obrazovka !== cil);
  const sekce = cil in UROVEN2 ? "projekty" : cil;   // úroveň 2 svítí vždy na Projektech
  $$(".lista a").forEach(a => a.dataset.cil === sekce ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  let nazev = NAZVY[cil];
  if (cil === "projekt") { const k = h.slice(8); nazev = PROJ[k] || "Projekt"; $("[data-projekt-nazev]").textContent = nazev;
    const r = $("[data-ramec]"); if (r.dataset.k !== k) { r.dataset.k = k; r.title = nazev; r.src = `/projekty/${k}/`; } }
  if (cil in UROVEN2) $$(`[data-obrazovka="${cil}"] [data-zpet]`).forEach(z => { const kam = predchozi === "projekty" ? "projekty" : "prehled";
    z.href = "#" + kam; z.setAttribute("aria-label", kam === "projekty" ? "Zpět na Projekty" : "Zpět na Přehled"); });
  document.title = `${nazev} · Domov (náčrt detailu)`;
  if (cil === "ukoly") {
    let k = h === "ukoly-vojta" ? "vojta" : ["ukoly-dnes", "ukoly-proslo", "ukoly-doma"].includes(h) ? "doma" : null;
    if (!k) try { k = localStorage.getItem("domov-ukoly"); } catch (_) {}
    volba(k || "doma");
    const kotva = h !== "ukoly" && document.getElementById(h);
    if (kotva && kotva.offsetParent && !["ukoly-vojta", "ukoly-doma"].includes(h)) kotva.scrollIntoView(); else scrollTo(0, 0);
  } else scrollTo(0, 0);
  if (!(cil in UROVEN2)) predchozi = cil;
  dlazdiceRozdel();
  if (cil === "prehled") ustup();
}

document.addEventListener("click", ev => {
  const b = ev.target.closest("[data-volba]"); if (b) volba(b.dataset.volba, true);
  const z = ev.target.closest("[data-zpet]"); if (z && history.length > 1 && predchozi) { ev.preventDefault(); location.hash = z.getAttribute("href"); }
  const l = ev.target.closest("[data-list]"); if (l) $(`[data-list-okno="${l.dataset.list}"]`).hidden = false;
  if (ev.target.closest("[data-zavrit]") || ev.target.matches(".list-pozadi")) $$(".list-pozadi").forEach(x => x.hidden = true);
  const o = ev.target.closest("[data-obnovit]"); if (o) toast(STAV === "offline" ? "Pořád offline. Zkusím to znovu za chvíli." : "Aktualizováno (náčrt: data se nemění)");
});
document.addEventListener("change", ev => {
  const l = ev.target.closest(".ukol"); if (!l) return;
  if (STAV === "offline") { ev.target.checked = !ev.target.checked; toast("Jsi offline. Odškrtni, až bude spojení."); return; }
  l.classList.toggle("hotovo", ev.target.checked);
  toast(ev.target.checked ? "Odškrtnuto. Vrátíš ho dalším klepnutím na úkol." : "Vráceno mezi úkoly");
});
const hl = $("[data-hledat]");
if (hl) hl.addEventListener("input", () => { const q = hl.value.trim().toLowerCase(); let n = 0;
  $$('[data-obrazovka="nakupy"] .radek').forEach(r => { const v = !q || r.textContent.toLowerCase().includes(q); skryj(r, !v); n += v; });
  $$('[data-obrazovka="nakupy"] details').forEach(x => x.open = !!q); $("[data-nic]").hidden = n > 0; });
matchMedia("(min-width: 600px)").addEventListener("change", ukaz);
addEventListener("resize", () => { clearTimeout(ukaz.r); ukaz.r = setTimeout(() => { if (!$('[data-obrazovka="prehled"]').hidden) ustup(); }, 100); });
addEventListener("hashchange", ukaz);
(document.fonts ? document.fonts.ready : Promise.resolve()).then(ukaz); ukaz();
"""

def stranka(d, st, popis):
    m = priprav(d)
    m["cas_dat"] = cas_z(d["ted"])
    return f"""<!DOCTYPE html>
<html lang="cs">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Přehled · Domov (náčrt detailu)</title>
<link rel="stylesheet" href="/design-system/tokeny.css">
<link rel="stylesheet" href="/design-system/komponenty.css">
</head>
<body>
<!-- Domov, fáze 3 Detail, směr A, Smaragd 1.3. Stav: {popis}. Data: snímek /api/prehled {d['ted']} (prehled.json). Statické, nic se neukládá. -->
<div class="aplikace">
{lista(st)}
<div>
{obrazovka_prehled(d, m, st)}
{obrazovka_ukoly(d, m, st)}
{obrazovka_nakupy(d, m, st)}
{obrazovka_projekty(d, m, st)}
{obrazovka_souteze(d, m, st)}
{obrazovka_majetek(d, m, st)}
{obrazovka_minie(d, m, st)}
{obrazovka_projekt()}
</div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>{JS.replace("__STAV__", st)}</script>
</body>
</html>
"""


# ---------------- stavy (upravené kopie snímku, jen v náčrtu) ----------------
HLASKA = "Rohlík mě odhlásil. Přihlas se v appce Rohlíku na Macu, ať připravím páteční košík."
def lidske(d):
    """Příklad hlášky podle pravidla (DETAIL, Texty hlášek). Záloha z dat už funguje (Minie ji opravila)."""
    d = copy.deepcopy(d); d["upozorneni"] = [HLASKA]; return d

def nejhorsi_den(d):
    """2 dnešní věci, 2 prošlé, dlouhá hláška (kritik B2)."""
    d = copy.deepcopy(d)
    for s in d["pripominky"]:
        if s["nazev"] == "Domácí práce":
            for x in s["polozky"]:
                if "modrý záchod" in x["text"]: x["termin"] = "16. 12. 2026"
    d["upozorneni"] = [HLASKA + " Bez přihlášení košík na sobotu nebude a nákup v pátek musíte objednat ručně."]
    return d

def prazdny(d):
    d = copy.deepcopy(d)
    for s in d["pripominky"]: s["polozky"] = []
    d["kalendar"] = []; d["upozorneni"] = []
    for u in d["ukoly_vojta"]: u["hotovo"] = True
    s = d["souteze_stat"]; s["vyhry"] = []; s["brzy_vysledky"] = []; s["po_tydnech"] = []
    s["celkem"].update(hrano=0, cekame=0, vyhrano=0, win_rate=0, ziskano_kc=0)
    s["osoby"] = {k: dict(o, hrano=0, cekame=0, vyhrano=0, prohrano=0, ziskano_kc=0) for k, o in s["osoby"].items()}
    d["souteze"] = "SOUHRN: dnes se nehrálo"
    d["knihy"]["penize"]["vydelano"] = 0
    d["majetek"] = {"aktualizovano": d["majetek"]["aktualizovano"], "polozek": 0, "k_overeni": 0, "kategorie": [], "navrhy_prodeje": []}
    return d

def chyba(d):
    d = copy.deepcopy(d)
    d["pripominky"] = None          # export Připomínek se nepovedl
    d["souteze_stat"] = {"chyba": "soubor nejde přečíst"}
    d["majetek"] = {"chyba": "prehled.json nejde přečíst"}
    d["ulohy"] = None
    return d

def hodne_dat(d):
    """Hodně dat: 100 nákupů, 100 domácích věcí, 40 úkolů Vojty s dlouhým textem, 6 dnes, 9 prošlých, 3 problémy, limity."""
    d = copy.deepcopy(d)
    ted = date.fromisoformat(d["ted"][:10])
    nak = next(s for s in d["pripominky"] if s["nazev"] == "Nákupy")
    zaklad = [x["text"] for x in nak["polozky"] if not x["termin"]]
    nak["polozky"] += [{"text": f"{zaklad[i % len(zaklad)]} (další {i // len(zaklad) + 2})", "termin": None, "proslo": False} for i in range(100 - len(nak["polozky"]))]
    dp = next(s for s in d["pripominky"] if s["nazev"] == "Domácí práce")
    zakl = [x["text"] for x in dp["polozky"]]
    nove = []
    for i in range(100):
        r = -9 + i if i < 9 else (0 if i < 15 else i)
        t = ted + timedelta(days=r)
        nove.append({"text": zakl[i % len(zakl)] + ("" if i < len(zakl) else f" ({i // len(zakl) + 1}.)"), "termin": f"{t.day}. {t.month}. {t.year}", "proslo": r < 0})
    dp["polozky"] = nove
    otev = [u for u in d["ukoly_vojta"] if not u["hotovo"]]
    dl = max(d["ukoly_vojta"], key=lambda u: len(u["text"]))
    d["ukoly_vojta"] = [dict(dl, hotovo=False, skupina="1. Teď u Macu – rychlé (do 10 min)")] + [dict(otev[i % len(otev)], text=otev[i % len(otev)]["text"] + ("" if i < len(otev) else f" ({i // len(otev) + 1}.)")) for i in range(39)] + [u for u in d["ukoly_vojta"] if u["hotovo"]]
    d["ukoly_vojta"].sort(key=lambda u: u["skupina"])
    d["upozorneni"] = [HLASKA, "Ranní export Připomínek se nepovedl, úkoly jsou ze včerejška. Zkusím to znovu v 7:30."]
    rut = d["ulohy"]["launchd"]["rutiny"]
    for x in rut:
        if x["id"] == "cz.minie.lego": x["stav"] = "chyba"; x["pozn"] = "Hlídač LEGA ráno nedoběhl, Bazoš neodpovídal. Zkusím to zítra ve 4:30."
    d["limity"] = {"pet_hodin_zbyva": 22, "pet_hodin_do": "23:00", "tyden_zbyva": 89, "cas": d["ted"]}
    s = d["souteze_stat"]
    s["vyhry"] = (s["vyhry"] * 4)[:12]; s["brzy_vysledky"] = (s["brzy_vysledky"] * 6)[:30]
    s["celkem"]["ziskano_kc"] = 128950; d["knihy"]["penize"]["vydelano"] = 12450
    kat = d["majetek"]["kategorie"]
    for k in kat:
        if k["polozky"]: k["polozky"] = (k["polozky"] * 3)[: max(k["polozek"] * 3, 1)]; k["polozek"] = len(k["polozky"])
    d["majetek"]["polozek"] = sum(k["polozek"] for k in kat)
    return d


STAVY = [
    ("domov.html", "bezny", lidske(D0), "běžný den, data 16. 12. (hláška je příklad)"),
    ("nejhorsi-den.html", "bezny", nejhorsi_den(D0), "nejhorší den (2 dnes, 2 prošlé, dlouhá hláška)"),
    ("hodne-dat.html", "bezny", hodne_dat(D0), "hodně dat (100 nákupů, 100 doma, 40 úkolů, 3 upozornění, limity)"),
    ("prazdny.html", "bezny", prazdny(D0), "prázdný (nic dnes, žádné úkoly ani nákupy)"),
    ("nacitani.html", "nacitani", lidske(D0), "načítání (.kostra)"),
    ("chyba.html", "bezny", chyba(lidske(D0)), "chyba po kartách (Připomínky a Soutěže se nenačetly)"),
    ("offline.html", "offline", lidske(D0), "offline (poslední data, odškrtávání po připojení)"),
]

ROZCESTNIK = [
    ("Přehled · běžný den", "domov.html"), ("Přehled · nejhorší den", "nejhorsi-den.html"),
    ("Přehled · písmo 130 %, rozpočet iPhonu 679", "domov.html?pismo=130&rozpocet=679"),
    ("Přehled · písmo 130 %, rozpočet Androidu 664", "domov.html?pismo=130&rozpocet=664"),
    ("Přehled · tmavý režim", "domov.html?rezim=tmavy"),
    ("Úkoly · Doma", "domov.html#ukoly-doma"), ("Úkoly · Pro Vojtu", "domov.html#ukoly-vojta"),
    ("Nákupy", "domov.html#nakupy"), ("Projekty", "domov.html#projekty"),
    ("Soutěže", "domov.html#souteze"), ("Majetek", "domov.html#majetek"), ("Stav Minie", "domov.html#minie"),
    ("Projekt Knihy uvnitř appky", "domov.html#projekt/knizni-nakupy"),
]
STAVY_ODKAZY = [("Prázdný", "prazdny.html"), ("Načítání", "nacitani.html"), ("Chyba po kartách", "chyba.html"),
                ("Offline", "offline.html"), ("Hodně dat", "hodne-dat.html"), ("Hodně dat · Úkoly Pro Vojtu", "hodne-dat.html#ukoly-vojta"),
                ("Hodně dat · Stav Minie s limity", "hodne-dat.html#minie")]

def rozcestnik():
    r = lambda n, u: f'<a class="radek" href="{u}"><span class="na-radek">{n}</span>{ik("dal")}</a>'
    return f"""<!DOCTYPE html>
<html lang="cs">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Domov · detail směru A</title>
<link rel="stylesheet" href="/design-system/tokeny.css">
<link rel="stylesheet" href="/design-system/komponenty.css">
</head>
<body>
<main class="obrazovka prehledova" data-sablona="seznam">
{hlavicka("Domov · detail směru A", f"Náčrty obrazovek a stavů · Smaragd 1.3 · data z {den_z(D0['ted'])} {cas_z(D0['ted'])}")}
<div class="mrizka">
<section class="karta"><h2>{ik("kocka")}Obrazovky</h2>{"".join(r(n, u) for n, u in ROZCESTNIK)}</section>
<section class="karta"><h2>{ik("info")}Stavy</h2>{"".join(r(n, u) for n, u in STAVY_ODKAZY)}</section>
</div>
<p class="slabe">Klepni v náčrtu na dlaždice, řádky a lištu, jako v appce. Odškrtnutí se nikam neukládá.</p>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    for soubor, st, d, popis in STAVY:
        open(os.path.join(VYSTUP, soubor), "w").write(stranka(d, st, popis))
    open(os.path.join(VYSTUP, "index.html"), "w").write(rozcestnik())
    m = priprav(D0)
    print("doma", {k: len(x) for k, x in m["doma"].items()}, "nakupy", {k: len(x) for k, x in m["nakupy"].items()}, "vojta", len(m["otevrene"]), "hlasky", m["hlasky"])
